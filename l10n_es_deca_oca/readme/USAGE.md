**Issue a DeCA PDF**

Only Inventory users can print or share a DeCA.

1. Open an eligible outgoing or enabled incoming transfer.
2. Fill in the required carrier and vehicle fields on the **DeCA** tab and save the record.
3. Click **Print DeCA**.

Odoo validates the saved transfer, partner, carrier, vehicle, and cargo data before issuing a PDF. Missing or invalid data blocks internal printing only and leaves any previously issued PDF unchanged.

- The first valid print issues immutable version `1` and attaches the PDF to the transfer.
- Subsequent prints compare current printed business values against the latest issued version. If printed values changed, Odoo issues a new immutable version. If printed values are unchanged, Odoo reuses the existing PDF bytes.

**Post-completion vehicle and authorization history**

If you change the main licence plate, trailer licence plate, or special traffic authorisations after a transfer is completed, Odoo stores the previous non-empty values in history. Subsequent DeCA PDF versions print those previous values struck through.

**Cargo quantities and weight precision**

- Cancelled stock moves are omitted from the cargo table and total weight.
- Each cargo line displays the actual quantity when nonzero, or the planned quantity when actual quantity is zero.
- Weights in kilograms (`kg`) use that same quantity basis without intermediate rounding, converting mass units or product weight in Odoo's effective weight unit to preserve precision.
- An invalid effective weight unit or a positive cargo weight too small to display at six decimal places blocks internal issuance.

**Share and download the latest issued PDF**

Click **Share DeCA** on an eligible transfer to open the public bearer download link.

- The bearer download endpoint returns only the latest issued PDF and never issues a PDF on HTTP `GET`.
- If no DeCA PDF has been issued yet, you must run **Print DeCA** first. Direct requests to the share URL before the first issuance return HTTP `404` (Not Found).
- Editing transfer data or leaving invalid source data after issuance does not change the latest issued PDF until an Inventory user runs **Print DeCA** again.
- The embedded QR code stays unchanged unless `web.base.url` or the transfer's access token changes.

**Security, retention, and storage limitations**

- **Bearer link exposure**: Anyone holding the share link or scanning the QR code can download the latest issued PDF without logging in. There is no built-in expiry or revocation UI, so distribute links only through authorized HTTPS channels.
- **Deletion and legal retention**: Issued DeCA attachments cannot be deleted directly while the transfer exists, but deleting the source transfer also deletes its issued PDFs. This module provides no legal retention or legal-compliance guarantee.
- **Storage migrations**: Generic writes to issued DeCA `ir.attachment` records are blocked by design. Storage or attachment migration procedures may fail and require prior technical assessment.
