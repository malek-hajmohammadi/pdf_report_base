from odoo import models, fields

class Student(models.Model):
    _name = 'school.student'
    _description = 'Student'

    student_number = fields.Char(string="شماره دانشجویی", required=True)
    first_name = fields.Char(string="نام", required=True)
    last_name = fields.Char(string="نام خانوادگی", required=True)

    mobile = fields.Char(string="Mobile")
    email = fields.Char(string="Email")

    entry_year = fields.Integer(string="سال ورود")
    # department_id = fields.Many2one('school.department', string="Department")
    #
    # enrollment_ids = fields.One2many('school.enrollment', 'student_id', string="Enrollments")
