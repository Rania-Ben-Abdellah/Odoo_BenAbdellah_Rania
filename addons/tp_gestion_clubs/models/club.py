from odoo import models, fields , api

class TpClub(models.Model):
    _name = "tp.club"
    _description = "Club étudiant"

    name = fields.Char(string="Nom du club", required=True)
    responsable = fields.Char(string="Responsable")
    date_debut = fields.Date(string="Date de début")
    statut = fields.Selection([
        ("brouillon", "Brouillon"),
        ("en_cours", "En cours"),
        ("termine", "Terminé"),
    ], string="Statut", default="brouillon")
    description = fields.Text(string="Description")
    
    etudiant_ids = fields.One2many(
    "tp.etudiant",
    "club_id",
    string="Étudiants"
)
    activite_ids = fields.One2many("tp.activite", "club_id", string="Activités")

    nb_etudiants = fields.Integer(
        string="Nb étudiants",
        compute="_compute_nb_etudiants",
        store=True
)
    @api.depends("etudiant_ids")
    def _compute_nb_etudiants(self):
        for rec in self:
            rec.nb_etudiants = len(rec.etudiant_ids)