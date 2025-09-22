# -*- encoding: utf-8 -*-
{
    'name': 'E-Commerce Insights',
    'version': '18.0.1.0.0',
    'category': 'E-Commerce',
    'summary': 'Cloud-Deployed E-Commerce with Customer Analytics & Fraud Detection',
    'description': """
        Advanced E-Commerce Platform with
        Customer Behavior Analytics, Fraud Detection,
        and Smart Approvals.
    """,
    'author': 'Mijanur Rahman',
    'license': 'LGPL-3',
    'sequence': 1,
    # 'website': 'https://github.com/yourusername/yourrepo',
    'depends': ['base', 'contacts', 'sale', 'stock', 'website_sale'],
    'data': [
        # 'security/ir.model.access.csv',
        'views/website_visitor_views.xml',
    ],
    'assets': {},
    'installable': True,
    'application': True,
}
