# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Wahari HR Default',
    'version': '1.0',
    'category': 'Human Resources',
    'summary': 'Connector for all HR modules and branding customization',
    'description': """
        This module connects all HR community modules and customizes the attendance kiosk mode.
    """,
    'author': 'Wahari',
    'website': 'https://v18.wahari.com',
    'depends': [
        'hr',
        'hr_attendance',
        'hr_contract',
        'hr_expense',
        'hr_holidays',
        'hr_recruitment',
        'hr_skills',
        'om_hr_payroll',
        'om_hr_payroll_account',
        'website_hr_recruitment',
    ],
    'data': [
        'views/kiosk_templates.xml',
    ],
    'assets': {
        'web.assets_backend': [],
        'hr_attendance.assets_public_attendance': [
            'v18_wahari_default_hr/static/src/scss/kiosk_redesign.scss',
            'v18_wahari_default_hr/static/src/public_kiosk/public_kiosk_app.xml',
        ],
    },
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
