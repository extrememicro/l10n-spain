# Copyright 2026 Acysos S.L.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import http
from odoo.http import content_disposition, request
from odoo.tools import consteq


class DecaController(http.Controller):
    @http.route(
        ["/my/picking/<int:picking_id>"], type="http", auth="public", methods=["GET"]
    )
    def public_delivery_portal(self, picking_id=None, access_token=None, **kw):
        picking = request.env["stock.picking"].sudo().browse(picking_id).exists()
        token = picking.deca_access_token if picking else False
        if (
            not token
            or not access_token
            or not consteq(token.encode(), access_token.encode())
        ):
            return request.make_response("Not Found", status=404)
        # Read only the issued snapshot. Never validate mutable report data,
        # compute its hash, generate a token or invoke a renderer on public GET.
        attachment = picking.deca_attachment_id
        if (
            not picking.l10n_es_show_deca
            or not attachment
            or attachment.deca_source_id != picking.id
            or attachment.res_model != "stock.picking"
            or attachment.res_id != picking.id
            or attachment.company_id != picking.company_id
            or attachment.deca_version != picking.deca_version
            or not attachment.deca_content_hash
            or attachment.deca_content_hash != picking.deca_content_hash
            or attachment.public
            or attachment.access_token
            or attachment.type != "binary"
            or attachment.mimetype != "application/pdf"
        ):
            return request.make_response("Not Found", status=404)
        pdf_content = attachment.raw
        if not pdf_content:
            return request.make_response("Not Found", status=404)
        return request.make_response(
            pdf_content,
            headers=[
                ("Content-Type", "application/pdf"),
                (
                    "Content-Disposition",
                    content_disposition(f"DeCA - {picking.name}.pdf"),
                ),
                ("Cache-Control", "no-store"),
                ("X-Content-Type-Options", "nosniff"),
            ],
        )
