from ukol4.nakladak import Nakladak
from ukol4.nakladak_exception import NakladakException

tatra = Nakladak()
tatra.naloz(2000)
try:
 tatra.vyloz(3000)
except NakladakException as e:
    print(e)
tatra.vypis()