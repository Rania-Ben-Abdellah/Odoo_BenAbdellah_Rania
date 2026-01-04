from odoo import models, fields, api
from odoo.exceptions import ValidationError

class TpActivite(models.Model):
    _name = "tp.activite"
    _description = "Activité de club"
    _order = "date_debut desc"

    name = fields.Char(string="Titre", required=True)
    club_id = fields.Many2one("tp.club", string="Club", required=True, ondelete="cascade")

    type_activite = fields.Selection([
        ("reunion", "Réunion"),
        ("atelier", "Atelier"),
        ("evenement", "Événement"),
        ("competition", "Compétition"),
    ], string="Type", default="reunion", required=True)

    date_debut = fields.Datetime(string="Début", required=True)
    date_fin = fields.Datetime(string="Fin", required=True)

    lieu = fields.Char(string="Lieu")
    responsable = fields.Char(string="Responsable")
    description = fields.Text(string="Description")

    etat = fields.Selection([
        ("planifiee", "Planifiée"),
        ("en_cours", "En cours"),
        ("terminee", "Terminée"),
        ("annulee", "Annulée"),
    ], string="État", default="planifiee", required=True)

    @api.constrains("date_debut", "date_fin")
    def _check_dates(self):
        for rec in self:
            if rec.date_fin and rec.date_debut and rec.date_fin <= rec.date_debut:
                raise ValidationError("La date de fin doit être après la date de début.")
