from odoo import models, fields

class Classt(models.Model):
    _name = 'school.classt'
    _description = 'Classt'

    course_id = fields.Many2one('school.course', string="Course", required=True)
    semester_id = fields.Many2one('school.semester', string="Semester", required=True)

    class_code = fields.Char(string="Class Code")
    capacity = fields.Integer(string="Capacity")
    schedule = fields.Char(string="Schedule")

    enrollment_ids = fields.One2many('school.enrollment', 'class_id', string="Enrollments")
