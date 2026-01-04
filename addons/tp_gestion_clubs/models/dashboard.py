from odoo import models, fields, api

class TpClubDashboard(models.TransientModel):
    _name = "tp.club.dashboard"
    _description = "Dashboard Clubs"

    total_clubs = fields.Integer(string="Total clubs", compute="_compute_kpi")
    total_etudiants = fields.Integer(string="Total étudiants", compute="_compute_kpi")
    total_activites = fields.Integer(string="Total activités", compute="_compute_kpi")
    clubs_actifs = fields.Integer(string="Clubs actifs", compute="_compute_kpi")

    def _compute_kpi(self):
        Club = self.env["tp.club"]
        Etudiant = self.env["tp.etudiant"]
        Activite = self.env["tp.activite"]

        for rec in self:
            rec.total_clubs = Club.search_count([])
            rec.total_etudiants = Etudiant.search_count([])
            rec.total_activites = Activite.search_count([])
            rec.clubs_actifs = Club.search_count([("statut", "=", "en_cours")])
