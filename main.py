
from pyscript import document
from html import escape


# =====================================
# 1. ICT CLUB MEMBERSHIP CHECKER
# =====================================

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


# =====================================
# 2. NON-METALS SEARCH
# =====================================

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


# =====================================
# 3. NICKNAME GENERATOR
# =====================================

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


# =====================================
# 4. SKU GENERATOR
# =====================================

def SKU_generator(event=None):

    category = document.getElementById("category").value
    product_name = document.getElementById("product_name").value
    stock_qty = document.getElementById("stock_qty").value

    output = document.getElementById("sku_output")

    if not product_name.strip():
        output.innerText = "Please enter a product name."
        return

    if not stock_qty.strip():
        output.innerText = "Please enter the stock quantity."
        return

    try:
        stock_qty = int(stock_qty)

        if stock_qty < 0:
            output.innerText = "Stock quantity cannot be negative."
            return

    except ValueError:
        output.innerText = "Please enter a valid stock quantity."
        return

    category_code = category[:3].upper()
    product_code = product_name[:4].upper()

    sku = category_code + "-" + product_code + "-" + str(stock_qty)

    output.innerHTML = f"""
        <div>Generated SKU:</div>
        <div class="generated-sku">{escape(sku)}</div>
    """


# =====================================
# 5. COFFEE SHOP ORDER AND RECEIPT
# =====================================

def create_order(event=None):

    prod1 = document.getElementById("item1")
    prod2 = document.getElementById("item2")
    prod3 = document.getElementById("item3")
    prod4 = document.getElementById("item4")
    prod5 = document.getElementById("item5")

    price1 = 99
    price2 = 129
    price3 = 159
    price4 = 159
    price5 = 129

    subtotal = (
        price1 * prod1.checked +
        price2 * prod2.checked +
        price3 * prod3.checked +
        price4 * prod4.checked +
        price5 * prod5.checked
    )

    if subtotal == 0:
        document.getElementById("show").innerText = (
            "Please select at least one item."
        )
        return

    tax = subtotal * 0.12
    total = subtotal + tax

    receipt = "<h3>Receipt</h3>"

    if prod1.checked:
        receipt += """
        <div class="receipt-row">
            <span>Americano</span>
            <span>₱99.00</span>
        </div>
        """

    if prod2.checked:
        receipt += """
        <div class="receipt-row">
            <span>Spanish Latte</span>
            <span>₱129.00</span>
        </div>
        """

    if prod3.checked:
        receipt += """
        <div class="receipt-row">
            <span>Cold Brew</span>
            <span>₱159.00</span>
        </div>
        """

    if prod4.checked:
        receipt += """
        <div class="receipt-row">
            <span>Affogato</span>
            <span>₱159.00</span>
        </div>
        """

    if prod5.checked:
        receipt += """
        <div class="receipt-row">
            <span>Caramel Macchiato</span>
            <span>₱129.00</span>
        </div>
        """

    receipt += f"""
        <div class="receipt-row receipt-total">
            <span>Subtotal</span>
            <span>₱{subtotal:.2f}</span>
        </div>

        <div class="receipt-row">
            <span>VAT (12%)</span>
            <span>₱{tax:.2f}</span>
        </div>

        <div class="receipt-row receipt-total">
            <span>Total</span>
            <span>₱{total:.2f}</span>
        </div>
    """

    document.getElementById("show").innerHTML = receipt
