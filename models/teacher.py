from odoo import models, fields

class Teacher(models.Model):
    _name = 'school.teacher'
    _description = 'Teacher'

    name = fields.Char(string="Teacher Name", required=True)
    email = fields.Char(string="Email")
    mobile = fields.Char(string="Mobile")

    course_ids = fields.One2many('school.course', 'teacher_id', string="Courses")
