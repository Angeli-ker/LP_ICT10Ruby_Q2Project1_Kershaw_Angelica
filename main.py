
from pyscript import document
from html import escape



club_members = [
    "John Doe",
    "Maria Santos",
    "Alex Cruz",
    "Jane Smith",
    "Juan Dela Cruz"
]


def verify_candidate(event=None):

    first_name = document.getElementById("first-name").value.strip()
    last_name = document.getElementById("last-name").value.strip()

    result = document.getElementById("result")

    if not first_name or not last_name:
        result.innerText = "Please enter your first and last name."
        return

    full_name = first_name + " " + last_name

    is_member = full_name.casefold() in [
        name.casefold() for name in club_members
    ]

    messages = {
        True: f"Congratulations {full_name}! You are now part of the ICT club.",
        False: f"Sorry {full_name}, your name is not on the list."
    }

    result.innerText = messages[is_member]



non_metals = {
    "Hydrogen": ("H", 1, 1.008),
    "Carbon": ("C", 6, 12.011),
    "Nitrogen": ("N", 7, 14.007),
    "Oxygen": ("O", 8, 15.999),
    "Phosphorus": ("P", 15, 30.974),
    "Sulfur": ("S", 16, 32.06),
    "Selenium": ("Se", 34, 78.971)
}


def search(event=None):

    element = document.getElementById("element").value.strip().title()

    result = document.getElementById("result")

    if not element:
        result.innerText = "Please enter an element name."
        return

    data = non_metals.get(
        element,
        ("Element not found", "-", "-")
    )

    symbol, atomic_number, atomic_mass = data

    result.innerHTML = f"""
        <b>Symbol:</b> {symbol}<br>
        <b>Element:</b> {escape(element)}<br>
        <b>Atomic Number:</b> {atomic_number}<br>
        <b>Atomic Mass:</b> {atomic_mass}
    """



adjectives = [
    "Lovely", "Sunny", "Dreamy", "Sweet",
    "Bubbly", "Sparkly", "Cozy", "Happy",
    "Rosy", "Lucky"
]

nouns = [
    "Bunny", "Blossom", "Star", "Peach",
    "Butterfly", "Cookie", "Daisy", "Moon",
    "Cupcake", "Cloud"
]


def generate_nickname(event=None):

    first_name = document.getElementById("firstName").value.strip()
    last_name = document.getElementById("lastName").value.strip()

    result = document.getElementById("result")

    if not first_name or not last_name:
        result.innerText = "Please enter your first and last name."
        return

    full_name = (first_name + last_name).lower()

    hash_value = 0

    for character in full_name:
        hash_value = (
            hash_value * 31 + ord(character)
        ) % (2 ** 32)

    adjective = adjectives[hash_value % len(adjectives)]

    noun = nouns[
        (hash_value // len(adjectives)) % len(nouns)
    ]

    nickname = adjective + " " + noun

    result.innerHTML = f"""
        ✨ Hello, {escape(first_name)} {escape(last_name)}!
        <br>
        Your special nickname is:
        <br>
        <span class="generated-sku">
            {nickname} ♡
        </span>
        <br>
        Welcome to the Nickname Atlas!
    """




  
