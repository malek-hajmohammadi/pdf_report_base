from odoo import models, fields

class Course(models.Model):
    _name = 'school.course'
    _description = 'Course'

    name = fields.Char(string="نام درس", required=True)
    course_code = fields.Char(string="کد درس", required=True)
    unit_count = fields.Integer(string="واحد", required=True)

    # teacher_id = fields.Many2one('school.teacher', string="Teacher")
    # department_id = fields.Many2one('school.department', string="Department")
    #
    # class_ids = fields.One2many('school.classt', 'course_id', string="Classes")
