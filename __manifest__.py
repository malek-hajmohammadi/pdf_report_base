# -*- coding: utf-8 -*-
{
    'name': "school base",

    'summary': "",

    'description': """
Long description of module's purpose
    """,

    'author': "Malek Hajmohammadi",

    'category': 'Education',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/student_views.xml',
        'views/course_views.xml',
        # 'views/semester_views.xml',
        # 'views/teacher_views.xml',
        # 'views/department_views.xml',
        # 'views/classt_views.xml',
        # 'views/enrollment_views.xml',
        'views/school_menus.xml',
        'report/student_info_template.xml',
        'report/student_with_courses_template.xml',
        'report/report_actions.xml'
    ],
    'assets': {
        'web.report_assets_common': [
            'school_b/static/src/css/pdf_report_style.css'
        ],
        'web.report_assets_pdf': [
            'school_b/static/src/css/pdf_report_style.css'
        ]
    },

    "application": True,

}
