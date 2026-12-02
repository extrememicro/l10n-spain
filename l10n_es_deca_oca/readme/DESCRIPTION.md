Generate the Spanish Document for electronic Control of Administration (DeCA) from eligible Odoo 17.0 stock transfers (`l10n_es_deca_oca`, AGPL-3).

This module depends only on **Inventory** (`stock`) and does not include batch transfer support. Outgoing transfers are always eligible for DeCA. Incoming transfers are opt-in per operation type. Internal transfers are excluded.

Key capabilities include:

- Validating saved transfer, partner, vehicle, and cargo data before internal PDF issuance
- Issuing immutable versioned PDF attachments when printed values change, and reusing existing PDF bytes otherwise
- Showing struck-through plate and authorization history after transfer completion
- Calculating cargo quantities and weights in kilograms (`kg`) while excluding cancelled moves
- Sharing the latest issued PDF through a public bearer link and embedded QR code

This Odoo 17.0 version is based on the v18 proposal PR5362 (commit `808bcc3`), originating from v19 PR5281 merged on November 25, 2026.
