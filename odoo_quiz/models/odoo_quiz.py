from odoo import fields , models ,api



class OdooQuiz(models.Model):
    _name = 'odoo.quiz'


    name = fields.Char(string="Name", required=True)
    question = fields.Text(string="Question")
    answer = fields.Selection(
        [   ('null','Empty'),
            ('a','A'),
            ('b','B'),
            ('c','C'),
            ('d','D'),
        ],string="Answer",

    )
    correct_answer = fields.Selection(
        [('null','Empty'),
            ('a','A'),
            ('b','B'),
            ('c','C'),
            ('d','D'),
        ],string="Correct Answer",

    )
    is_correct = fields.Boolean(string="Correct",compute='_compute_is_correct',default=False)

    message = fields.Char(string="Result",compute='_compute_message')
    user = fields.Many2one('res.users',string="User")
    @api.depends('is_correct')
    def _compute_message(self):
        for rec in self:
            if rec.is_correct:
                rec.message = "Correct ✅"
            else:
                rec.message = "Wrong ❌ "

    @api.depends('answer','correct_answer')
    def _compute_is_correct(self):
        for rec in self:
            rec.is_correct = rec.answer == rec.correct_answer

    @api.onchange('question')
    def _onchange_question(self):
        self.answer = False



    quiz_line_ids = fields.One2many('odoo.quiz.lines', 'quiz_line_id', string="Quiz Lines")

class OdooQuizLines(models.Model):
    _name = 'odoo.quiz.lines'

    name = fields.Char(string="Name",)
    quiz_line_id = fields.Many2one('odoo.quiz', string="Quiz")