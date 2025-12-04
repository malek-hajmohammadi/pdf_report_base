from odoo import models, fields

class Student(models.Model):
    _name = 'school.student'
    _description = 'Student'

    student_number = fields.Char(string="Student Number", required=True)
    first_name = fields.Char(string="First Name", required=True)
    last_name = fields.Char(string="Last Name", required=True)

    mobile = fields.Char(string="Mobile")
    email = fields.Char(string="Email")

    entry_year = fields.Integer(string="Entry Year")
    # department_id = fields.Many2one('school.department', string="Department")
    #
    # enrollment_ids = fields.One2many('school.enrollment', 'student_id', string="Enrollments")
