# class Kitob:
#     def __init__(self,nomi):
#         self.nomi=nomi
#         self.oquvchilar=[]
# kitob=Kitob("Python asoslari")
# print(kitob.oquvchilar)
#############################################
# class Kutubxona:
#     def __init__(self,nomi):
#         self.nomi=nomi
#     def malumot(self):
#         return self.nomi
# kutubxona1=Kutubxona("Usmon Nosir")
# kutubxona2=Kutubxona("Milliy kutubxona")
# print(kutubxona1.malumot())
# print(kutubxona2.malumot())
###############################################
class Oquvchi:
    def __init__(self,ism):
        self.ism=ism
class Kitob:
    def __init__(self,nomi):
        self.nomi=nomi
        self.oquvchilar=[]
    def berish(self,oquvchilar):
        self.oquvchilar.append(oquvchi)
kitob=Kitob("Python asoslari")
oquvchi=Oquvchi("Begzod")
kitob.berish(oquvchi)
for i in kitob.oquvchilar:
    print(i.ism)
