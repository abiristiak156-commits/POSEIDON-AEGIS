"""
Project: POSEIDON-AEGIS | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.naval_defense import NavalCombatDefense
from modules.naval_security import NavalCyberQuantum

if __name__ == "__main__":
    defense = NavalCombatDefense()
    sec = NavalCyberQuantum()
    print("MISSILE EW:", defense.engage_missile_ew(2.8, 18.5))
    print("TORPEDO AI:", defense.deploy_torpedo_decoy(45))
    print("UUV MINE:", defense.uuv_mine_scan(84.2))
    print("HYDRO-CRYPTO:", sec.encrypt_uuv_telemetry("MINE_COORD: 21.42N, 91.97E"))
    print("CORAL-SCADA:", sec.inspect_ship_scada(40, 82))
