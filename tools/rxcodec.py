# -*- coding: utf-8 -*-
"""
rxcodec — lecture/ecriture FIABLE des fichiers .rxdata de RPG Maker XP (Pokemon Essentials).

Pourquoi cet outil :
    Les .rxdata sont des objets serialises en Ruby Marshal. La lib `rubymarshal`
    LIT fidelement mais ECRIT mal les "liens d'objets" (elle ne memorise pas
    float / bignum / chaines binaires dans la table de liens, contrairement a Ruby).
    Resultat : un round-trip naif corrompait silencieusement un event.

    Ce module fournit `FaithfulWriter`, un writer corrige qui aligne exactement
    l'ensemble memorise sur celui de Ruby (et gere le cache CPython des bytes <= 1).

Garantie validee (2026-06-23) :
    Round-trip BYTE-IDENTIQUE sur les 107 maps + 15 autres fichiers Data du projet
    (seul PkmnAnimations.rxdata echoue : il utilise le token Ruby UCLASS 'C' non
    supporte par le reader de rubymarshal — sans rapport avec l'edition de maps).

Protocole de securite OBLIGATOIRE :
    - TOUJOURS faire un backup avant d'ecrire une vraie map (save_rxdata le fait).
    - Apres edition, RECOMPILER/tester dans le jeu (l'auteur), car seul RGSS valide
      definitivement le chargement.
    - Dessin des tuiles (geometrie) par script : possible via `tools/rxmap.py`
      (peinture de tuiles regulieres + copie de regions ; voir EDITING_PLAYBOOK section 4).
      Creation de map neuve : `rxmap.create_map` (clone + Table vierge + MapInfos ; section 4bis).

Dependance : pip install rubymarshal
"""
import io
import os
import shutil

from rubymarshal.reader import loads
from rubymarshal.writer import Writer, write as _write
from rubymarshal.classes import Symbol
from rubymarshal.constants import TYPE_STRING, TYPE_IVAR


class FaithfulWriter(Writer):
    """Writer corrige : memorise float / bignum / chaines binaires comme Ruby."""

    def _raw_string(self, encoded):
        self.fd.write(TYPE_STRING)
        self.write_long(len(encoded))
        self.fd.write(encoded)

    def _consume_slot(self):
        # consomme un index de lien sans cle reelle (immuables caches par CPython)
        self.objects[object()] = len(self.objects)

    def write_bytes(self, obj):
        if len(obj) <= 1:
            # bytes <= 1 octet : caches par CPython -> id() non fiable.
            # Ruby les ecrit en entier a chaque fois tout en consommant un index.
            self._consume_slot()
            self._raw_string(obj)
        elif self.must_write(obj):
            self._raw_string(obj)

    def write_ruby_string(self, obj):
        if self.must_write(obj):
            encoding = "utf-8"
            attributes = obj.attributes
            if "E" in attributes and not attributes["E"]:
                encoding = "latin-1"
            elif "encoding" in attributes:
                encoding = attributes["encoding"].decode()
            else:
                attributes["E"] = True
            encoded = obj.encode(encoding)
            self.fd.write(TYPE_IVAR)
            self._raw_string(encoded)
            self.write_attributes(attributes)

    def write_string(self, obj):
        if self.must_write(obj):
            encoded = obj.encode("utf-8")
            self.fd.write(TYPE_IVAR)
            self._raw_string(encoded)
            self.write_long(1)
            self.write(Symbol("E"))
            self.write(True)

    def write_float(self, obj):
        if self.must_write(obj):
            super().write_float(obj)

    def write_int(self, obj):
        if obj.bit_length() <= 5 * 8:
            super().write_int(obj)          # fixnum : non memorise (comme Ruby)
        elif self.must_write(obj):
            super().write_int(obj)          # bignum : memorise


def faithful_writes(obj):
    fd = io.BytesIO()
    _write(fd, obj, cls=FaithfulWriter)
    return fd.getvalue()


def load_rxdata(path):
    """Charge un .rxdata en arbre d'objets Python (rubymarshal)."""
    with open(path, "rb") as f:
        return loads(f.read())


def roundtrip_ok(path):
    """Verifie que le fichier round-trip byte-identique (securite avant edition)."""
    with open(path, "rb") as f:
        raw = f.read()
    return faithful_writes(loads(raw)) == raw


def save_rxdata(path, tree, backup=True):
    """Ecrit l'arbre dans le .rxdata. Fait un backup .bak par defaut.

    SECURITE : refuse d'ecrire si le fichier existant ne round-trip pas
    byte-identique (signe que le writer ne maitrise pas ce fichier).
    """
    if backup and os.path.exists(path):
        if not roundtrip_ok(path):
            raise RuntimeError(
                "ABANDON : %s ne round-trip pas byte-identique ; edition non sure."
                % path
            )
        shutil.copy2(path, path + ".bak")
    data = faithful_writes(tree)
    with open(path, "wb") as f:
        f.write(data)
    return len(data)
