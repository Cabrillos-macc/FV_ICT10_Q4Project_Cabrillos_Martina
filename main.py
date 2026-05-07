from pyscript import document


# this is the classmate class definition and helps hold one student's data
class Classmate:
   def __init__(self, name, section, favorite_subject):
       # these three attributes store the info we need per classmate


       self.name = name
       self.section = section
       self.favorite_subject = favorite_subject


   def introduce(self):  # the f-string makes the intro sentence thingy using the object's own data


       return f"Ciao! I'm {self.name} from {self.section}, and my favorite subject is <i> {self.favorite_subject}</i>."


# my initial list of classmates
classmates = [
   Classmate("Martina Cabrillos", "Topaz", "Math"),
   Classmate("Mike De Jesus", "Topaz", "PE"),
   Classmate("Marley Manese", "Topaz", "Philosophy"),
   Classmate("Cyrenne Mendez", "Topaz", "CAT"),
   Classmate("Nathan Tiongson", "Topaz", "Science"),
]


def render_classmates():   # this grabs the container div from index.html where all cards will live


   container = document.getElementById("classmate-list")
   container.innerHTML = ""
   # enumerate() gives us both the index (i) and the classmate object (c) at once
   for i, c in enumerate(classmates):
       card = document.createElement("div")
       card.className = "classmate-card"


       card.innerHTML = f"""
           <div class="classmate-number">#{i + 1}</div>
           <div class="classmate-info">
               <div class="classmate-name">{c.name}</div>
               <div class="classmate-intro">{c.introduce()}</div>
           </div>
       """
       container.appendChild(card)


def add_classmate(event=None): #this removes accidental leading/trailing spaces from user input
   message = document.getElementById("add-message")
   name = document.getElementById("new-name").value.strip()
   section = document.getElementById("new-section").value.strip()
   subject = document.getElementById("new-subject").value.strip()


   message.style.display = "block"


   if not name:
       message.className = "message error"
       message.innerHTML = "<b>heeey man!</b> Please enter a name."
       return
   if not section:
       message.className = "message error"
       message.innerHTML = "<b>heeey now!</b> Please enter a section."
       return
   if not subject:
       message.className = "message error"
       message.innerHTML = "<b>HEY!!</b> Kindly enter a favorite subject."
       return


   new_classmate = Classmate(name, section, subject)
   classmates.append(new_classmate)
   render_classmates()


   # this clears the inputs inputs
   document.getElementById("new-name").value = ""
   document.getElementById("new-section").value = ""
   document.getElementById("new-subject").value = ""


   message.className = "message success"
   message.innerHTML = f"<b>{name}</b> has been added to the class roster!"


# this renders/shows the classmates
render_classmates()
