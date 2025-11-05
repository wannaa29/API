import models
import schemas

from sqlalchemy.orm import Session


def get_karyawan(db: Session, karyawan_id: int):
    return db.query(models.Karyawan).filter(models.Karyawan.id == karyawan_id).first()


def get_karyawans(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Karyawan).offset(skip).limit(limit).all()


def create_karyawan(db: Session, karyawan: schemas.KaryawanCreate):
    db_karyawan = models.Karyawan(**karyawan.dict())
    db.add(db_karyawan)
    db.commit()
    db.refresh(db_karyawan)
    return db_karyawan


def update_karyawan(
    db: Session, karyawan_id: int, karyawan_update: schemas.KaryawanCreate
):
    db_karyawan = (
        db.query(models.Karyawan).filter(models.Karyawan.id == karyawan_id).first()
    )
    if db_karyawan:
        update_data = karyawan_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_karyawan, key, value)
        db.commit()
        db.refresh(db_karyawan)
    return db_karyawan


def delete_karyawan(db: Session, karyawan_id: int):
    db_karyawan = (
        db.query(models.Karyawan).filter(models.Karyawan.id == karyawan_id).first()
    )
    if db_karyawan:
        db.delete(db_karyawan)
        db.commit()
    return db_karyawan


# Tambahkan di crud.py
def get_karyawan_by_email(db: Session, email: str):
    return db.query(models.Karyawan).filter(models.Karyawan.email == email).first()


#######################################################################################
#######################################################################################


def get_inventaris(db: Session, inventaris_id: int):
    return (
        db.query(models.Inventaris)
        .filter(models.Inventaris.id == inventaris_id)
        .first()
    )


def get_inventariss(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Inventaris).offset(skip).limit(limit).all()


def create_inventaris(db: Session, inventaris: schemas.InventarisCreate):
    db_inventaris = models.Inventaris(**inventaris.dict())
    db.add(db_inventaris)
    db.commit()
    db.refresh(db_inventaris)
    return db_inventaris


def update_inventaris(
    db: Session, inventaris_id: int, inventaris_update: schemas.InventarisCreate
):
    db_inventaris = (
        db.query(models.Inventaris)
        .filter(models.Inventaris.id == inventaris_id)
        .first()
    )
    if db_inventaris:
        update_data = inventaris_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_inventaris, key, value)
        db.commit()
        db.refresh(db_inventaris)
    return db_inventaris


def delete_inventaris(db: Session, inventaris_id: int):
    db_inventaris = (
        db.query(models.Inventaris)
        .filter(models.Inventaris.id == inventaris_id)
        .first()
    )
    if db_inventaris:
        db.delete(db_inventaris)
        db.commit()
    return db_inventaris


def get_dokter(db: Session, dokter_id: int):
    return db.query(models.Dokter).filter(models.Dokter.id == dokter_id).first()


def get_dokters(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Dokter).offset(skip).limit(limit).all()


def create_dokter(db: Session, dokter: schemas.DokterCreate):
    db_dokter = models.Dokter(**dokter.dict())
    db.add(db_dokter)
    db.commit()
    db.refresh(db_dokter)
    return db_dokter


def delete_dokter(db: Session, dokter_id: int):
    db_dokter = db.query(models.Dokter).filter(models.Dokter.id == dokter_id).first()
    if db_dokter:
        db.delete(db_dokter)
        db.commit()
    return db_dokter


# --- CRUD Jadwal (TAMBAHKAN INI) ---
def get_jadwal(db: Session, jadwal_id: int):
    return db.query(models.Jadwal).filter(models.Jadwal.id == jadwal_id).first()


def get_jadwals(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Jadwal).offset(skip).limit(limit).all()


def create_jadwal(db: Session, jadwal: schemas.JadwalCreate):
    # Validasi: pastikan dokter ada
    db_dokter = (
        db.query(models.Dokter).filter(models.Dokter.id == jadwal.dokter_id).first()
    )
    if not db_dokter:
        return None  # Kembalikan None jika dokter tidak ditemukan

    db_jadwal = models.Jadwal(**jadwal.dict())
    db.add(db_jadwal)
    db.commit()
    db.refresh(db_jadwal)
    return db_jadwal


def delete_jadwal(db: Session, jadwal_id: int):
    db_jadwal = db.query(models.Jadwal).filter(models.Jadwal.id == jadwal_id).first()
    if db_jadwal:
        db.delete(db_jadwal)
        db.commit()
    return db_jadwal
