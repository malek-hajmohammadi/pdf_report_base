from odoo import models, fields

class Enrollment(models.Model):
    _name = 'school.enrollment'
    _description = 'Enrollment'

    # student_id = fields.Many2one('school.student', string="Student", required=True)
    # course_id = fields.Many2one('school.course', string="Course", required=True)



    grade = fields.Float(string="Final Grade")
