"""Test of the Yemen matcher (countries/yemen-match.json) and Yemen's picture screens. Offline; exit code 1 when a case fails."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from openmuseum import country_match, withhold_extra
C = [
 ("culture", dict(place=["Southwestern Arabia"])),                                   # Met
 ("culture", dict(culture=["Southwest Arabian"], place=["Southwestern Arabia"])),    # Met
 ("place", dict(place=["Yemen"])), ("place", dict(place=["Yemen, Sana'a"])), ("place", dict(place=["San'a", "Yemen"])),
 ("place", dict(place=["probably Yemen"])), ("place", dict(place=["Cairo and Yemen"])), ("place", dict(place=["Saudi Arabia or Yemen"])),
 ("depicts", dict(place=["Egypt"], title=["Brazier of Rasulid Sultan al-Malik al-Muzaffar Shams al-Din Yusuf ibn 'Umar"])),
 ("depicts", dict(place=["Cairo", "Egypt"], title=["Tray of Yemeni Sultan al-Mu'ayyad ibn Yusuf"])),
 ("culture", dict(place=["South Arabia"], title=["Incense Burner"])), ("culture", dict(place=["South Arabia"], culture=["Sabaean"])),
 ("place", dict(place=["South Arabia"], culture=["Qatabanian"])), ("place", dict(place=["Yemen,Timna"])), ("place", dict(place=["Timna"], culture=["Qatabanian"])),
 ("place", dict(place=["Aden"])), ("place", dict(place=["Holland,India,Aden"])), ("place", dict(place=["Mocha"], title=["View of the port"])),
 ("place", dict(culture=["Yemenite Jewish"])), ("place", dict(place=["Hadhramaut"])), ("place", dict(place=["Socotra Island"])), ("place", dict(place=["Zabid"])),
 (None, dict(place=["Israel, Timna"], culture=["Egyptian"])), (None, dict(place=["Gulf of Aden"])), (None, dict(place=["England, Staffordshire"], title=["Mocha ware jug"])),
 (None, dict(place=["Aden, New York"])), (None, dict(place=["Ethiopia, Yeha"], culture=["Sabaean"])), (None, dict(place=["Najran, Saudi Arabia"], culture=["South Arabian"])),
 (None, dict(place=["Oman, Khor Rori"], culture=["South Arabian"])), (None, dict(place=["Egypt"], culture=["Mamluk"], title=["Basin"])), (None, dict(place=["Arabia"])),
 (None, dict(place=["France"], title=["Ordonnance"], text=["mentions Yemen once"])), (None, dict(place=["Sudan"], culture=["Meroitic"])), (None, dict(place=["Wadena, Minnesota"])), (None, dict(title=["Mlle. La Sana, Paris"])), (None, dict(title=["Myrrha, retired into the country of the Sabeans"])), ("place", dict(place=["Sana'a"])),
]
bad = 0
for want, f in C:
    r = country_match("yemen", **f)
    if r["tier"] != want: bad += 1; print("FAIL", want, r["tier"], f, r.get("reason"), r.get("terms"))
W = [(True, "Refugees in a camp near Aden", "photograph"), (True, "The Prophet Yusuf at the well", "painting"), (True, "Wounded men at Aden", "photograph"),
     (False, "Tray of Yemeni Sultan al-Mu'ayyad Da'ud ibn Yusuf", "metalwork"), (False, "Coin of Imam Yahya", "coin"), (False, "Street in Aden", "photograph")]
for want, t, k in W:
    g = bool(withhold_extra("yemen", t, "", k).get("image_withheld"))
    if g != want: bad += 1; print("FAIL screen", want, g, t)
print("yemen matcher:", len(C) + len(W), "cases,", bad, "failed"); sys.exit(bool(bad))
