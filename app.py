from flask import Flask, jsonify, request
from extensions import db, migrate
from models import Zaposlenik, Usluga, RadnoMjesto, Termin
from flask_cors import CORS
from sqlalchemy import or_
from datetime import datetime

app = Flask(__name__)
CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:@localhost/aup"

db.init_app(app)
migrate.init_app(app, db)


@app.route('/')
def index():
    return "Beauty Salon API - Početna"


# ====================== ZAPOSLENICI ======================
@app.route('/zaposlenici', methods=['GET'])
def zaposlenici():
    zaposlenici_list = Zaposlenik.query.all()
    return jsonify([z.to_dict() for z in zaposlenici_list])


@app.route('/zaposlenici/<int:id>', methods=['GET'])
def zaposlenik(id):
    zaposlenik = Zaposlenik.query.filter_by(id=id).first()
    return zaposlenik.to_dict()


@app.route('/zaposlenici', methods=['POST'])
def novi_zaposlenik():
    data = request.get_json()
    zaposlenik = Zaposlenik(
        ime=data.get('ime'),
        prezime=data.get('prezime'),
        email=data.get('email'),
        titula=data.get('titula'),
        telefon=data.get('telefon'),
        radno_iskustvo=data.get('radno_iskustvo')
    )
    db.session.add(zaposlenik)
    db.session.commit()
    return "Uspješno dodano."


@app.route('/zaposlenici/<int:id>', methods=['DELETE'])
def izbrisi_zaposlenika(id):
    zaposlenik = Zaposlenik.query.filter_by(id=id).first()
    db.session.delete(zaposlenik)
    db.session.commit()
    return "Izbrisano"


@app.route('/zaposlenici/<int:id>', methods=['PUT'])
def uredi_zaposlenika(id):
    zaposlenik = Zaposlenik.query.filter_by(id=id).first()
    data = request.get_json()
    zaposlenik.ime = data.get('ime')
    zaposlenik.prezime = data.get('prezime')
    zaposlenik.email = data.get('email')
    zaposlenik.titula = data.get('titula')
    zaposlenik.telefon = data.get('telefon')
    zaposlenik.radno_iskustvo = data.get('radno_iskustvo')
    db.session.commit()
    return "Napravljene promjene"


# ====================== USLUGE ======================
@app.route('/usluge', methods=['GET'])
def usluge():
    usluge_list = Usluga.query.all()
    return jsonify([u.to_dict() for u in usluge_list])


@app.route('/usluge', methods=['POST'])
def nova_usluga():
    data = request.get_json()
    usluga = Usluga(
        naziv=data.get('naziv'),
        cijena=data.get('cijena'),
        trajanje_min=data.get('trajanje_min'),
        opis=data.get('opis'),
        kategorija=data.get('kategorija'),
        zaposlenik_id=data.get('zaposlenik_id')
    )
    db.session.add(usluga)
    db.session.commit()
    return "Uspješno dodano."


# ====================== RADNA MJESTA ======================
@app.route('/radna_mjesta', methods=['GET'])
def radna_mjesta():
    mjesta = RadnoMjesto.query.all()
    return jsonify([m.to_dict() for m in mjesta])


@app.route('/radna_mjesta', methods=['POST'])
def novo_radno_mjesto():
    data = request.get_json()
    mjesto = RadnoMjesto(
        oznaka=data.get('oznaka'),
        tip=data.get('tip'),
        kapacitet=data.get('kapacitet')
    )
    db.session.add(mjesto)
    db.session.commit()
    return "Radno mjesto dodano."


# ====================== TERMINI ======================
@app.route('/termini', methods=['GET'])
def termini():
    termini_list = Termin.query.all()
    return jsonify([t.to_dict() for t in termini_list])


@app.route('/termini', methods=['POST'])
def novi_termin():
    data = request.get_json()
    termin = Termin(
        datum=datetime.strptime(data.get('datum'), '%Y-%m-%d').date(),
        vrijeme_pocetka=datetime.strptime(data.get('vrijeme_pocetka'), '%H:%M').time(),
        trajanje_min=data.get('trajanje_min'),
        zaposlenik_id=data.get('zaposlenik_id'),
        usluga_id=data.get('usluga_id'),
        radno_mjesto_id=data.get('radno_mjesto_id'),
        klijent_ime=data.get('klijent_ime'),
        klijent_telefon=data.get('klijent_telefon')
    )
    db.session.add(termin)
    db.session.commit()
    return "Termin uspješno dodan."


if __name__ == '__main__':
    app.run(debug=True, port=5005)