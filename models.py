from sqlalchemy.orm import backref
from extensions import db


class Zaposlenik(db.Model):
    __tablename__ = "zaposlenici"

    id = db.Column(db.Integer, primary_key=True)
    ime = db.Column(db.String(30), nullable=False)
    prezime = db.Column(db.String(30), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    telefon = db.Column(db.String(20), nullable=True)
    titula = db.Column(db.String(40), nullable=True)  # npr. "Frizer", "Kozmetičar"
    radno_iskustvo = db.Column(db.Integer, nullable=True)

    usluge = db.relationship("Usluga", backref="izvrsitelj", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "ime": self.ime,
            "prezime": self.prezime,
            "email": self.email,
            "telefon": self.telefon,
            "titula": self.titula,
            "radno_iskustvo": self.radno_iskustvo
        }


class Usluga(db.Model):
    __tablename__ = "usluge"

    id = db.Column(db.Integer, primary_key=True)
    naziv = db.Column(db.String(80), nullable=False)
    cijena = db.Column(db.Float, nullable=False)
    trajanje_min = db.Column(db.Integer, nullable=False)
    opis = db.Column(db.Text, nullable=True)
    kategorija = db.Column(db.String(50), nullable=True)  # Frizerske, Kozmetičke, Nokti...

    zaposlenik_id = db.Column(db.Integer, db.ForeignKey("zaposlenici.id"), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "naziv": self.naziv,
            "cijena": self.cijena,
            "trajanje_min": self.trajanje_min,
            "opis": self.opis,
            "kategorija": self.kategorija,
            "zaposlenik_ime_prezime": f"{self.izvrsitelj.ime} {self.izvrsitelj.prezime}"
            if self.izvrsitelj else ""
        }


class RadnoMjesto(db.Model):
    __tablename__ = "radna_mjesta"

    id = db.Column(db.Integer, primary_key=True)
    oznaka = db.Column(db.String(50), nullable=False, unique=True)  # npr. "Stol 1", "Frizerska stanica 3"
    tip = db.Column(db.String(50), nullable=True)  # "Frizerski", "Kozmetički", "Manikura"
    kapacitet = db.Column(db.Integer, nullable=False, default=1)
    opis = db.Column(db.String(100), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "oznaka": self.oznaka,
            "tip": self.tip,
            "kapacitet": self.kapacitet,
            "opis": self.opis
        }


class Termin(db.Model):
    __tablename__ = "termini"

    id = db.Column(db.Integer, primary_key=True)
    datum = db.Column(db.Date, nullable=False)
    vrijeme_pocetka = db.Column(db.Time, nullable=False)
    trajanje_min = db.Column(db.Integer, nullable=False)

    zaposlenik_id = db.Column(db.Integer, db.ForeignKey("zaposlenici.id"), nullable=False)
    usluga_id = db.Column(db.Integer, db.ForeignKey("usluge.id"), nullable=False)
    radno_mjesto_id = db.Column(db.Integer, db.ForeignKey("radna_mjesta.id"), nullable=True)

    klijent_ime = db.Column(db.String(60), nullable=False)
    klijent_telefon = db.Column(db.String(20), nullable=True)
    status = db.Column(db.String(20), default="zakazan")  # zakazan, zavrsen, otkazan

    def to_dict(self):
        return {
            "id": self.id,
            "datum": self.datum.strftime("%Y-%m-%d"),
            "vrijeme_pocetka": self.vrijeme_pocetka.strftime("%H:%M"),
            "trajanje_min": self.trajanje_min,
            "zaposlenik_id": self.zaposlenik_id,
            "usluga_id": self.usluga_id,
            "radno_mjesto_id": self.radno_mjesto_id,
            "klijent_ime": self.klijent_ime,
            "klijent_telefon": self.klijent_telefon,
            "status": self.status
        }