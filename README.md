# POS Show Price - Odoo 18

Display product prices directly in the POS product grid for better visibility and faster decision-making.

## Features

- ✅ Shows product sale price below the product name in POS grid
- ✅ Uses active pricelist for accurate pricing
- ✅ Minimal performance impact
- ✅ Clean integration with Odoo 18 POS UI
- ✅ Bootstrap-compatible styling

## Installation

1. Copy this module to your Odoo addons directory
2. Update apps list: Apps → Update Apps List
3. Install: Search "POS Show Price" → Install
4. Restart POS session

## Technical Details

### Architecture
- **Pure XML/CSS solution** - No JavaScript patches needed
- **XPath inheritance** - Extends `point_of_sale.ProductCard` template
- **Performance optimized** - Direct price access from `props.product.lst_price`

### File Structure
```
pos_show_price/
├── __manifest__.py                    # Module metadata
├── static/src/
│   ├── xml/product_card.xml          # Template extension
│   └── css/pos_show_price.css        # Price styling
└── README.md
```

### Implementation
- **Template inheritance**: Uses `t-inherit-mode="extension"` on ProductCard
- **XPath selector**: `//div[hasclass('product-name')]` with `position="after"`
- **Price formatting**: `env.utils.formatCurrency(props.product.lst_price)`

## Version

- **Odoo Version**: 18.0
- **Module Version**: 1.0.0
- **License**: LGPL-3

## Author

ODODEVS
