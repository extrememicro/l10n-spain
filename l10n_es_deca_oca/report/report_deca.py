# Copyright 2026 Acysos S.L.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, models


class ReportDeca(models.AbstractModel):
    _name = "report.l10n_es_deca_oca.report_deca"
    _description = "DeCA Report"

    @api.model
    def _get_report_values(self, docids, data=None):
        """Validate internal rendering and supply its normalized business values."""
        pickings = self.env["stock.picking"].browse(
            [docids] if isinstance(docids, int) else docids
        )
        pickings._check_deca_access()
        pickings._check_deca_required_fields()
        # HTML previews also include the bearer QR. PDF issuance creates the token
        # before hashing, so its later HTML rendering performs no token write.
        pickings._ensure_deca_access_token()
        return {
            "doc_ids": pickings.ids,
            "doc_model": "stock.picking",
            "docs": pickings,
            "deca_values": {
                picking.id: picking._get_deca_report_data() for picking in pickings
            },
        }
