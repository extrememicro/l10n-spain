**Operation types**

Outgoing operation types always allow DeCA without extra configuration. Internal operation types are excluded.

To enable DeCA for incoming transfers:

1. Go to **Inventory > Configuration > Operation Types**.
2. Open the incoming operation type.
3. Enable **Enable DeCA**.

**Sender, recipient, and carrier VAT (NIF)**

Ensure the sender, recipient, and carrier contact each have a VAT (NIF) configured on their partner record.

- On outgoing transfers, the sender is the warehouse partner (or the company partner if no warehouse partner is set), and the recipient is the transfer partner.
- On enabled incoming transfers, the sender is the transfer partner, and the recipient is the warehouse partner (or the company partner if no warehouse partner is set).

**Transfer vehicle and carrier fields**

On the **DeCA** tab of an eligible transfer, Inventory users configure:

- **Carrier contact** (required, with VAT/NIF)
- **Main vehicle or tractor licence plate** (required)
- **Trailer or semi-trailer licence plate** (optional)
- **Special traffic authorisations** (optional)

**Public URL and weight unit settings**

- **Authorized base URL**: Share links and QR codes use the `web.base.url` system parameter. Set `web.base.url` to an HTTPS address reachable by authorized recipients.
- **Product weight unit**: Cargo weights convert to kilograms (`kg`) using Odoo's effective product weight unit. If you change the effective product weight unit setting, stored `deca_weight` values on existing moves and transfers require recomputation.
