from odoo import models, fields

class Department(models.Model):
    _name = 'school.department'
    _description = 'Department'

    name = fields.Char(string="Department Name", required=True)

    student_ids = fields.One2many('school.student', 'department_id', string="Students")
    course_ids = fields.One2many('school.course', 'department_id', string="Courses")
