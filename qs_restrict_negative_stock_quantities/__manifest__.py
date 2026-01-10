# -*- coding: utf-8 -*-
{
    'name': 'Qalam Solutions Restrict Negative Stock Quantities',
    'version': '0.1',
    'category': 'Point of Sale',
    'summary': 'POS Restrict Negative Stock Quantities',
    'description': """This module is providing validation to  
                    - restrict selling a product from POS if the stock quantity is negative or zero 
                    - allow selling if the stock quantity is positive.
                    """,
    'author': "Qalam Solutions",
    'website': "https://qalamsolutions.com/",
    'depends': ['point_of_sale','base'],
    'data': [
    ],
    
    "assets": {
        "point_of_sale._assets_pos": [

        ],
    },
    'license': 'LGPL-3',
    'installable': True,
    'auto_install': False,
    'application': False,
}
