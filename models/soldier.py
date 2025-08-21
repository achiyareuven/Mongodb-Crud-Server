from pydantic import BaseModel


class Soldier:
    _id_counter = 0


    def __init__(self,first_name,last_name,phone_number,rank):
        type(self)._id_counter += 1
        self.id = type(self)._id_counter
        self.first_name=first_name
        self.last_name=last_name
        self.phone_number=phone_number
        self.rank=rank


    def to_dict(self):
        return {
            "id": self.id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "phone_number": self.phone_number,
            "rank": self.rank,
        }







