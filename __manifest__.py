# -*- coding: utf-8 -*-
{
    "name": "POS Show Price",
    "summary": "Display product prices in POS product grid",
    "description": """
        Point of Sale - Show Product Prices
        ====================================
        Displays the product sale price directly in the POS product grid,
        below each product name for better visibility.
        
        "Features":
        "---------":
        "* Shows formatted price using active pricelist",
        "* Clean integration with Odoo 18 POS interface",
        "* Minimal performance impact",
        """,
    "version": "18.0.1.0.2",
    "category": "Point of Sale",
    "author": "Adderly Marte",
    "website": "https://renace.tech",
    "license": "LGPL-3",
    "depends": ["point_of_sale"],
    "data": [],
    "assets": {
        "point_of_sale._assets_pos": [
            "pos_show_price/static/src/xml/product_card.xml",
            "pos_show_price/static/src/css/pos_show_price.css",
        ],
    },
    "installable": True,
    "application": False,
    "auto_install": False,
}
