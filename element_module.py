"""
element_module.py
-----------------
โมดูลสำหรับคำนวณข้อมูลธาตุ มีฟังก์ชันหลัก 2 ตัว

1) get_atom_info(element)
   -> เลขอะตอม, เวเลนซ์อิเล็กตรอน, การจัดเรียงอิเล็กตรอนแบบย่อ

2) compare_nuclides(element1, mass1, element2, mass2)
   -> เปรียบเทียบว่าเป็นไอโซโทป / ไอโซโทน / ไอโซบาร์ หรือไม่

ใส่ธาตุได้ 3 แบบ: สัญลักษณ์ (Fe) / ชื่ออังกฤษ (iron) / ชื่อไทย (เหล็ก)
"""

# สัญลักษณ์ธาตุลำดับที่ 1-118 (index 0 = H, เลขอะตอม = index + 1)
SYMBOLS = [
    "H", "He",
    "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar",
    "K", "Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn",
    "Ga", "Ge", "As", "Se", "Br", "Kr",
    "Rb", "Sr", "Y", "Zr", "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd",
    "In", "Sn", "Sb", "Te", "I", "Xe",
    "Cs", "Ba", "La", "Ce", "Pr", "Nd", "Pm", "Sm", "Eu", "Gd", "Tb", "Dy",
    "Ho", "Er", "Tm", "Yb", "Lu", "Hf", "Ta", "W", "Re", "Os", "Ir", "Pt",
    "Au", "Hg", "Tl", "Pb", "Bi", "Po", "At", "Rn",
    "Fr", "Ra", "Ac", "Th", "Pa", "U", "Np", "Pu", "Am", "Cm", "Bk", "Cf",
    "Es", "Fm", "Md", "No", "Lr", "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds",
    "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og",
]

# ชื่อภาษาอังกฤษ (ตัวพิมพ์เล็ก) เรียงตามเลขอะตอมเหมือน SYMBOLS
ENGLISH_NAMES = [
    "hydrogen", "helium",
    "lithium", "beryllium", "boron", "carbon", "nitrogen", "oxygen", "fluorine", "neon",
    "sodium", "magnesium", "aluminium", "silicon", "phosphorus", "sulfur", "chlorine", "argon",
    "potassium", "calcium", "scandium", "titanium", "vanadium", "chromium", "manganese",
    "iron", "cobalt", "nickel", "copper", "zinc",
    "gallium", "germanium", "arsenic", "selenium", "bromine", "krypton",
    "rubidium", "strontium", "yttrium", "zirconium", "niobium", "molybdenum", "technetium",
    "ruthenium", "rhodium", "palladium", "silver", "cadmium",
    "indium", "tin", "antimony", "tellurium", "iodine", "xenon",
    "cesium", "barium", "lanthanum", "cerium", "praseodymium", "neodymium", "promethium",
    "samarium", "europium", "gadolinium", "terbium", "dysprosium",
    "holmium", "erbium", "thulium", "ytterbium", "lutetium", "hafnium", "tantalum", "tungsten",
    "rhenium", "osmium", "iridium", "platinum",
    "gold", "mercury", "thallium", "lead", "bismuth", "polonium", "astatine", "radon",
    "francium", "radium", "actinium", "thorium", "protactinium", "uranium", "neptunium",
    "plutonium", "americium", "curium", "berkelium", "californium",
    "einsteinium", "fermium", "mendelevium", "nobelium", "lawrencium", "rutherfordium",
    "dubnium", "seaborgium", "bohrium", "hassium", "meitnerium", "darmstadtium",
    "roentgenium", "copernicium", "nihonium", "flerovium", "moscovium", "livermorium",
    "tennessine", "oganesson",
]

# ชื่อภาษาไทย เรียงตามเลขอะตอมเหมือน SYMBOLS
THAI_NAMES = [
    "ไฮโดรเจน", "ฮีเลียม",
    "ลิเทียม", "เบริลเลียม", "โบรอน", "คาร์บอน", "ไนโตรเจน", "ออกซิเจน", "ฟลูออรีน", "นีออน",
    "โซเดียม", "แมกนีเซียม", "อะลูมิเนียม", "ซิลิคอน", "ฟอสฟอรัส", "ซัลเฟอร์", "คลอรีน", "อาร์กอน",
    "โพแทสเซียม", "แคลเซียม", "สแกนเดียม", "ไทเทเนียม", "วาเนเดียม", "โครเมียม", "แมงกานีส",
    "เหล็ก", "โคบอลต์", "นิกเกิล", "ทองแดง", "สังกะสี",
    "แกลเลียม", "เจอร์เมเนียม", "สารหนู", "ซีลีเนียม", "โบรมีน", "คริปทอน",
    "รูบิเดียม", "สตรอนเชียม", "อิตเทรียม", "เซอร์โคเนียม", "ไนโอเบียม", "โมลิบดีนัม", "เทคนีเชียม",
    "รูทีเนียม", "โรเดียม", "แพลเลเดียม", "เงิน", "แคดเมียม",
    "อินเดียม", "ดีบุก", "พลวง", "เทลลูเรียม", "ไอโอดีน", "ซีนอน",
    "ซีเซียม", "แบเรียม", "แลนทานัม", "ซีเรียม", "เพรซีโอดิเมียม", "นีโอดิเมียม", "โพรมีเทียม",
    "ซาแมเรียม", "ยูโรเพียม", "แกโดลิเนียม", "เทอร์เบียม", "ดิสโพรเซียม",
    "โฮลเมียม", "เออร์เบียม", "ทูเลียม", "อิตเทอร์เบียม", "ลูทีเชียม", "แฮฟเนียม", "แทนทาลัม", "ทังสเตน",
    "รีเนียม", "ออสเมียม", "อิริเดียม", "แพลทินัม",
    "ทองคำ", "ปรอท", "แทลเลียม", "ตะกั่ว", "บิสมัท", "พอโลเนียม", "แอสทาทีน", "เรดอน",
    "แฟรนเซียม", "เรเดียม", "แอกทิเนียม", "ทอเรียม", "โพรแทกทิเนียม", "ยูเรเนียม", "เนปทูเนียม",
    "พลูโทเนียม", "อะเมริเซียม", "คิวเรียม", "เบอร์คีเลียม", "แคลิฟอร์เนียม",
    "ไอน์สไตเนียม", "เฟอร์เมียม", "เมนเดลีเวียม", "โนเบเลียม", "ลอว์เรนเซียม", "รัทเทอร์ฟอร์เดียม",
    "ดุบเนียม", "ซีบอร์เกียม", "โบห์เรียม", "ฮัสเซียม", "ไมต์เนเรียม", "ดาร์มสตัดเทียม",
    "เรินต์เกเนียม", "โคเปอร์นิเซียม", "นิโฮเนียม", "เฟลโรเวียม", "มอสโกเวียม", "ลิเวอร์มอเรียม",
    "เทนเนสซีน", "โอกาเนสซอน",
]

# ชื่อเรียกอื่นที่พบบ่อย -> เลขอะตอม
NAME_ALIASES = {
    "aluminum": 13, "sulphur": 16, "caesium": 55,
    "อลูมิเนียม": 13, "ซิลิกอน": 14, "กำมะถัน": 16, "แอนติโมนี": 51,
}

# ลำดับการเติมอิเล็กตรอนตามกฎ Aufbau (Madelung)
FILL_ORDER = [
    "1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p", "5s", "4d",
    "5p", "6s", "4f", "5d", "6p", "7s", "5f", "6d", "7p",
]

# ความจุสูงสุดของแต่ละซับเชลล์
CAPACITY = {"s": 2, "p": 6, "d": 10, "f": 14}

# แก๊สมีตระกูล: (เลขอะตอม, สัญลักษณ์, จำนวนซับเชลล์แรกใน FILL_ORDER ที่เต็มแล้ว)
NOBLE_GASES = [
    (2, "He", 1),
    (10, "Ne", 3),
    (18, "Ar", 5),
    (36, "Kr", 8),
    (54, "Xe", 11),
    (86, "Rn", 15),
]

# ธาตุที่การจัดเรียงอิเล็กตรอนไม่เป็นไปตามลำดับปกติ (ค่าที่ระบุคือจำนวนอิเล็กตรอนจริง)
EXCEPTIONS = {
    24: {"4s": 1, "3d": 5},               # Cr
    29: {"4s": 1, "3d": 10},              # Cu
    41: {"5s": 1, "4d": 4},               # Nb
    42: {"5s": 1, "4d": 5},               # Mo
    44: {"5s": 1, "4d": 7},               # Ru
    45: {"5s": 1, "4d": 8},               # Rh
    46: {"5s": 0, "4d": 10},              # Pd
    47: {"5s": 1, "4d": 10},              # Ag
    57: {"4f": 0, "5d": 1},               # La
    58: {"4f": 1, "5d": 1},               # Ce
    64: {"4f": 7, "5d": 1},               # Gd
    78: {"6s": 1, "5d": 9},               # Pt
    79: {"6s": 1, "5d": 10},              # Au
    89: {"5f": 0, "6d": 1},               # Ac
    90: {"5f": 0, "6d": 2},               # Th
    91: {"5f": 2, "6d": 1},               # Pa
    92: {"5f": 3, "6d": 1},               # U
    93: {"5f": 4, "6d": 1},               # Np
    96: {"5f": 7, "6d": 1},               # Cm
    103: {"6d": 0, "7p": 1},              # Lr
}

_SUPERSCRIPT = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def get_atom_info(element):
    """
    [ฟังก์ชันที่ 1] รับธาตุ (สัญลักษณ์ / ชื่ออังกฤษ / ชื่อไทย) แล้วคืนค่า dict:
        symbol            : สัญลักษณ์ธาตุ
        name_en           : ชื่อธาตุภาษาอังกฤษ เช่น "Iron"
        atomic_number     : เลขอะตอม (Z)
        valence_electrons : เวเลนซ์อิเล็กตรอน
        short_config      : การจัดเรียงอิเล็กตรอนแบบย่อ เช่น "[Ar] 3d⁶ 4s²"

    หมายเหตุ: เวเลนซ์อิเล็กตรอน = จำนวนอิเล็กตรอนในระดับพลังงานนอกสุด
    (n สูงสุด) ของส่วนที่อยู่นอกแก๊สมีตระกูล
    """
    # 0) หาเลขอะตอมจากสิ่งที่ผู้ใช้พิมพ์
    text = str(element).strip()
    if text.capitalize() in SYMBOLS:
        z = SYMBOLS.index(text.capitalize()) + 1
    elif text.lower() in ENGLISH_NAMES:
        z = ENGLISH_NAMES.index(text.lower()) + 1
    elif text in THAI_NAMES:
        z = THAI_NAMES.index(text) + 1
    elif text.lower() in NAME_ALIASES:
        z = NAME_ALIASES[text.lower()]
    else:
        raise ValueError(f"ไม่พบธาตุ '{text}' (กรอกเป็นสัญลักษณ์ ชื่ออังกฤษ หรือชื่อไทยก็ได้)")
    symbol = SYMBOLS[z - 1]

    # 1) เติมอิเล็กตรอนตามกฎ Aufbau
    config = {}
    remaining = z
    for sub in FILL_ORDER:
        put = min(CAPACITY[sub[1]], remaining)
        config[sub] = put
        remaining -= put

    # 2) แก้ค่าสำหรับธาตุที่เป็นข้อยกเว้น
    for sub, electrons in EXCEPTIONS.get(z, {}).items():
        config[sub] = electrons

    # 3) หาแก๊สมีตระกูลที่ใช้ย่อ (ตัวที่ใหญ่สุดที่เลขอะตอมน้อยกว่าธาตุนี้)
    core_symbol = None
    core_count = 0
    for ng_z, ng_symbol, ng_count in NOBLE_GASES:
        if ng_z < z:
            core_symbol, core_count = ng_symbol, ng_count

    # 4) ซับเชลล์ที่อยู่นอกแก๊สมีตระกูล (เฉพาะที่มีอิเล็กตรอน)
    outer = [s for s in FILL_ORDER[core_count:] if config[s] > 0]
    outer.sort(key=lambda s: (int(s[0]), "spdf".index(s[1])))  # เรียงตาม n แล้ว l

    # 5) เวเลนซ์อิเล็กตรอน = อิเล็กตรอนในชั้น n สูงสุด
    max_n = max(int(s[0]) for s in outer)
    valence = sum(config[s] for s in outer if int(s[0]) == max_n)

    # 6) จัดรูปแบบข้อความ
    parts = [f"{s}{str(config[s]).translate(_SUPERSCRIPT)}" for s in outer]
    short_config = " ".join(parts)
    if core_symbol:
        short_config = f"[{core_symbol}] {short_config}"

    return {
        "symbol": symbol,
        "name_en": ENGLISH_NAMES[z - 1].capitalize(),
        "atomic_number": z,
        "valence_electrons": valence,
        "short_config": short_config,
    }


def compare_nuclides(element1, mass1, element2, mass2):
    """
    [ฟังก์ชันที่ 2] เปรียบเทียบธาตุ 2 ตัว (ต้องระบุเลขมวลด้วย) ว่าเป็น
        ไอโซโทป  (Isotope) : เลขอะตอมเท่ากัน  เลขมวลต่างกัน
        ไอโซโทน  (Isotone) : จำนวนนิวตรอนเท่ากัน  เลขอะตอมต่างกัน
        ไอโซบาร์ (Isobar)  : เลขมวลเท่ากัน  เลขอะตอมต่างกัน
    คืนค่า dict ที่มี isotope / isotone / isobar (bool), result, reason
    และค่า z1, a1, n1, z2, a2, n2
    """
    z1 = get_atom_info(element1)["atomic_number"]
    z2 = get_atom_info(element2)["atomic_number"]
    a1, a2 = int(mass1), int(mass2)

    if a1 < z1 or a2 < z2:
        raise ValueError("เลขมวลต้องไม่น้อยกว่าเลขอะตอม")

    n1, n2 = a1 - z1, a2 - z2  # จำนวนนิวตรอน = A - Z

    isotope = (z1 == z2) and (a1 != a2)
    isobar = (a1 == a2) and (z1 != z2)
    isotone = (n1 == n2) and (z1 != z2)

    if z1 == z2 and a1 == a2:
        result = "Nuclide (same Element and Atomic Number)"
        reason = f"Z เท่ากัน ({z1}) และ A เท่ากัน ({a1})"
    elif isotope:
        result = "Isotope"
        reason = f"Atomic Number are equal (Z = {z1}) but the Mass Number are different ({a1} ≠ {a2})"
    elif isobar:
        result = "Isobar"
        reason = f"Mass Number are equal (A = {a1}) but the Atomic Number are different ({z1} ≠ {z2})"
    elif isotone:
        result = "Isotone"
        reason = f"Neutron Number are equal (n = {n1}) but the Atomic Number are different ({z1} ≠ {z2})"
    else:
        result = "Not Isotope , Isoton or Isobar"
        reason = "The Atomic Number , Mass Number and the Neutron Number are different"

    return {
        "isotope": isotope,
        "isotone": isotone,
        "isobar": isobar,
        "result": result,
        "reason": reason,
        "z1": z1, "a1": a1, "n1": n1,
        "z2": z2, "a2": a2, "n2": n2,
    }