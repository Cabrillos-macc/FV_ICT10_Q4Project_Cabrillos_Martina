import os
import numpy as np
import matplotlib.pyplot as plt


#This class stores the essential data / information for the rest of the functions in this python.
class Card:
    def __init__(self, name, description, image_path):
        self.name = name
        self.description = description
        self.image_path = image_path

    def to_html(self):
        return f"""
        <div class="card">
            <img src="{self.image_path}" alt="{self.name}">
            <div class="card-content">
                <h4>{self.name}</h4>
                <p>{self.description}</p>
            </div>
        </div>
        """


#Helps generate the images to their designated area. 
def generate_image(path, seed):
    np.random.seed(seed)

    data = np.random.rand(100, 100, 3)

    plt.imshow(data)
    plt.axis("off")
    plt.savefig(path, bbox_inches="tight")
    plt.close()


#Helps create the cards in the HTML
def create_cards():

    os.makedirs("images", exist_ok=True)

    names = [
        "Martina",
        "Zion",
        "Audrey",
        "JV",
        "Cyrenne",
        "Riso",
        "Fil",
        "Jarix"
    ]

    descriptions = [
        "3 Years Consecutive Dance Club Senior",
        "Verbal Commendation in Historical Crisis Committee",
        "Grade 10 Public Speaking Festival Winner",
        "Grade 6 Public Speaking Festival Winner",
        "Best in Leadership Award <br> Most dedicated CAT officer Award",
        "Marching Band Senior Group",
        "S.Y. 25-26 Upper Division Volleyball Boys Champion",
        "Pasig River Clean Up Committee"
    ]

    cards = []

    for i in range(8):

        img_path = f"images/img_{i}.png"

        generate_image(img_path, i)

        card = Card(
            names[i],
            descriptions[i],
            img_path
        )

        cards.append(card)

    return cards


#Helps generate the HTML
def generate_html(cards):

    cards_html = "".join([card.to_html() for card in cards])

    html = f"""
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>10-Topaz</title>

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600;700&family=DM+Serif+Display&display=swap" rel="stylesheet">

    <link rel="stylesheet" href="https://pyscript.net/releases/2025.8.1/core.css" />

    <script type="module" src="https://pyscript.net/releases/2025.8.1/core.js"></script>

    <style>

        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            font-family: 'DM Sans', sans-serif;
            background: linear-gradient(
                135deg,
                #ffeaee 0%,
                #f7faff 50%,
                #e8f4f5 100%
            );
            min-height: 100vh;
        }}

        .navbar {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 18px 40px;
            background: white;
            box-shadow: 0 4px 16px rgba(129, 187, 190, 0.14);
            color: #2d5d60;
        }}

        .navbar h2 {{
            margin: 0;
            font-size: 18px;
            font-weight: 700;
            color: #2d5d60;
            letter-spacing: 0.3px;
        }}

        .nav-links a {{
            color: #4a7a7d;
            text-decoration: none;
            margin-left: 25px;
            font-size: 14px;
            font-weight: 600;
            padding: 6px 14px;
            border-radius: 20px;
            transition: background 0.2s, color 0.2s;
        }}

        .nav-links a:hover {{
            background: #f0fafb;
            color: #2d5d60;
        }}

        .nav-links a.active {{
            background: #81bbbe;
            color: white;
        }}

        .title {{
            text-align: center;
            margin: 40px 0 28px;
            font-size: 2.4rem;
            color: #2d5d60;
            padding: 0 16px;
            font-weight: 700;
        }}

        .grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 25px;
            padding: 0 60px 40px;
            max-width: 1200px;
            margin: 0 auto;
        }}

        .card {{
            background: white;
            border-radius: 16px;
            box-shadow: 0 6px 20px rgba(129, 187, 190, 0.12);
            overflow: hidden;
            transition: transform 0.2s, box-shadow 0.2s;
        }}

        .card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 12px 28px rgba(129, 187, 190, 0.22);
        }}

        .card img {{
            width: 100%;
            height: 190px;
            object-fit: cover;
        }}

        .card-content {{
            padding: 14px 18px 20px;
        }}

        .card-content h4 {{
            margin: 0;
            font-size: 1.05rem;
            color: #2d5d60;
            font-weight: 700;
        }}

        .card-content p {{
            margin-top: 6px;
            font-size: 0.88rem;
            color: #4a7a7d;
        }}

        @media (max-width: 992px) {{
            .grid {{
                grid-template-columns: repeat(2, 1fr);
            }}
        }}

        @media (max-width: 600px) {{

            .navbar {{
                flex-direction: column;
                gap: 10px;
            }}

            .grid {{
                grid-template-columns: 1fr;
                padding: 0 20px 40px;
            }}

            .title {{
                font-size: 1.8rem;
            }}
        }}

    </style>
</head>

<body>

    <div class="navbar">

        <h2>10-Topaz</h2>

        <div class="nav-links">
            <a href="index.html">Classmates</a>
            <a href="page2.html">Attendance Tracker</a>
            <a href="page3.html" class="active">Gallery</a>
        </div>

    </div>

    <div class="title">
        Highlights of Our 10-Topaz Journey
    </div>

    <div class="grid">
        {cards_html}
    </div>

    <py-config>
        packages = ["numpy", "matplotlib"]
    </py-config>

    <py-script src="main3.py"></py-script>

</body>

</html>
"""

    return html


#Main function used for the whole page. 
def main():

    cards = create_cards()

    html_content = generate_html(cards)

    with open("page3.html", "w", encoding="utf-8") as f:
        f.write(html_content)

    print("page3.html generated successfully!")


#Ensures that every function runs and code is executed smoothly. 
if __name__ == "__main__":
    main()