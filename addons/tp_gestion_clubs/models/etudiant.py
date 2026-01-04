from odoo import models, fields

class TpEtudiant(models.Model):
    _name = "tp.etudiant"
    _description = "Etudiant"

    name = fields.Char(string="Nom complet", required=True)
    email = fields.Char(string="Email")
    telephone = fields.Char(string="Téléphone")

    filiere = fields.Selection([
        ("miage", "MIAGE"),
        ("iir", "IIR"),
        ("gi", "Génie Informatique"),
        ("autre", "Autre")
    ], string="Filière")

    date_inscription = fields.Date(string="Date d'inscription", default=fields.Date.today)

    club_id = fields.Many2one("tp.club", string="Club", ondelete="set null")
