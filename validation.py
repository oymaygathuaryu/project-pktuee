from database import insert_worker

def validate(ad, maas):
    if not id:
        print("Xəta: ID olmalıdır.")
        return False
    if len(ad.strip()) < 1:
        print("Xəta: Ad ən azı 1 hərfdən ibarət olmalıdır.")
        return False
    try:
        float(maas)
        return True
    except ValueError:
        print("Xəta: Maaş rəqəm olmalıdır.")
        return False

def add_worker(ad, maas):
    if validate(ad, maas):
        insert_worker(ad, float(maas))
        return True
    return False