from odoo import models, fields

class Course(models.Model):
    _name = 'school.course'
    _description = 'Course'

    name = fields.Char(string="نام درس", required=True)
    course_code = fields.Char(string="کد درس", required=True)
    unit_count = fields.Integer(string="واحد", required=True)

    student_id = fields.Many2one('school.student',string='دانشجو')