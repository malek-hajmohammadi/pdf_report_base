from odoo import models, fields

class Teacher(models.Model):
    _name = 'school.teacher'
    _description = 'Teacher'

    name = fields.Char(string="نام مدرس", required=True)
    email = fields.Char(string="ایمیل")
    mobile = fields.Char(string="موبایل")

    # course_ids = fields.One2many('school.course', 'teacher_id', string="Courses")
