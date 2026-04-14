{
    'name': 'Odoo Quiz',
    'version': '1.0',
    'category': 'Quiz',
    'summary': 'Odoo Quiz',
    'depends': [
        'base',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/quiz_views.xml',
    ],

    'installable': True,
    'application': True,



}