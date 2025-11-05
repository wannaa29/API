from pydantic import BaseModel, EmailStr
from datetime import date, time
from typing import Optional, List
from models import (
    JenisKelaminEnum,
    StatusEnum,
    KondisiEnum,
    StatusInventarisEnum,
    SpesialisEnum,
    HariEnum,
)


# Base schema
class KaryawanBase(BaseModel):
    nama: str
    tempat_lahir: Optional[str] = None
    tanggal_lahir: Optional[date] = None
    posisi: Optional[str] = None
    email: EmailStr
    jenis_kelamin: Optional[JenisKelaminEnum] = None
    tanggal_bergabung: Optional[date] = None
    status: Optional[StatusEnum] = StatusEnum.TRAINING


# Schema untuk membuat karyawan baru (request body)
class KaryawanCreate(KaryawanBase):
    pass


# Schema untuk response (menampilkan data)
class Karyawan(KaryawanBase):
    id: int

    class Config:
        from_attributes = True  # Untuk Pydantic v2 (sebelumnya orm_mode = True)


##########################################################################################
##########################################################################################


class InventarisBase(BaseModel):
    nama_alat: str
    kategori: str
    merk: Optional[str] = None
    model: Optional[str] = None
    nomor_seri: Optional[str] = None
    karyawan_id: Optional[int] = None
    tanggal_pembelian: Optional[date] = None
    kondisi: KondisiEnum = KondisiEnum.BAIK
    status: StatusInventarisEnum = StatusInventarisEnum.TERSEDIA


# Schema untuk membuat inventaris baru
class InventarisCreate(InventarisBase):
    pass


# Schema untuk response, menampilkan data karyawan terkait
class Inventaris(InventarisBase):
    id: int
    # Gunakan nested schema untuk menampilkan detail karyawan
    pemilik: Optional[Karyawan] = None

    class Config:
        from_attributes = True


class DokterBase(BaseModel):
    nama: str
    spesialis: SpesialisEnum


class DokterCreate(DokterBase):
    pass


class Dokter(DokterBase):
    id: int

    # Response bisa menyertakan daftar jadwal jika diperlukan
    # jadwal_praktek: List[Jadwal] = []
    class Config:
        from_attributes = True


# --- Schema untuk Jadwal (TAMBAHKAN INI) ---
class JadwalBase(BaseModel):
    dokter_id: int
    hari: HariEnum
    jam_mulai: time
    jam_selesai: time


class JadwalCreate(JadwalBase):
    pass


class Jadwal(JadwalBase):
    id: int
    # Menyertakan data dokter pemilik jadwal
    dokter: Dokter

    class Config:
        from_attributes = True
