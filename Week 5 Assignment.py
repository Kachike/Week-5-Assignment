class Superhero:
    """
    A class representing a superhero with unique powers and abilities
    """
    
    # Class attribute - shared by all superheroes
    universe = "Earth-616"
    total_heroes = 0
    
    def _init_(self, name, secret_identity, powers, energy_level=100, health=100):
        """
        Constructor to initialize superhero with unique values
        """
        self.name = name
        self.secret_identity = secret_identity
        self.powers = powers if isinstance(powers, list) else [powers]
        self.energy_level = energy_level
        self.health = health
        self.is_transformed = False
        self.equipment = []
        self.missions_completed = 0
        
        # Increment total heroes count
        Superhero.total_heroes += 1
        self.hero_id = Superhero.total_heroes
        
        print(f"🦸 Superhero #{self.hero_id} '{self.name}' created!")
    
    def use_power(self, power_index=0):
        """Use a specific power from the hero's power list"""
        if self.energy_level <= 10:
            print(f"⚠ {self.name} is too tired to use powers! Energy: {self.energy_level}")
            return False
        
        if power_index < len(self.powers):
            power = self.powers[power_index]
            energy_cost = 15
            self.energy_level -= energy_cost
            print(f"⚡ {self.name} uses {power}! Energy: {self.energy_level} (-{energy_cost})")
            return True
        else:
            print(f"❌ {self.name} doesn't have power at index {power_index}")
            return False
    
    def transform(self):
        """Transform between hero and civilian identity"""
        self.is_transformed = not self.is_transformed
        identity = self.name if self.is_transformed else self.secret_identity
        status = "transformed into superhero!" if self.is_transformed else "returned to civilian form"
        print(f"🦸‍♂ {self.secret_identity} {status}")
        return self.is_transformed
    
    def add_equipment(self, equipment):
        """Add equipment to the hero's arsenal"""
        self.equipment.append(equipment)
        print(f"🎒 {self.name} acquired: {equipment}")
    
    def complete_mission(self, mission_name, difficulty="medium"):
        """Complete a mission with varying difficulty levels"""
        difficulty_bonus = {"easy": 10, "medium": 25, "hard": 50, "impossible": 100}
        bonus = difficulty_bonus.get(difficulty, 20)
        
        self.missions_completed += 1
        self.energy_level -= 20
        self.health -= 5 if difficulty == "hard" else 0
        
        print(f"🎯 {self.name} completed: '{mission_name}' ({difficulty})")
        print(f"   Missions: {self.missions_completed} | Energy: {self.energy_level}")
        
        if self.missions_completed % 5 == 0:
            print(f"🏆 Achievement unlocked: {self.missions_completed} missions!")
        
        return bonus
    
    def rest(self):
        """Rest to recover energy and health"""
        old_energy = self.energy_level
        old_health = self.health
        
        self.energy_level = min(100, self.energy_level + 40)
        self.health = min(100, self.health + 10)
        
        print(f"💤 {self.name} is resting...")
        print(f"   Energy: {old_energy} → {self.energy_level}")
        print(f"   Health: {old_health} → {self.health}")
    
    def display_status(self):
        """Display current status of the superhero"""
        print(f"\n{'='*50}")
        print(f"🦸 SUPERHERO STATUS: {self.name}")
        print(f"{'='*50}")
        print(f"Secret Identity: {self.secret_identity}")
        print(f"Current Form: {'Superhero' if self.is_transformed else 'Civilian'}")
        print(f"Powers: {', '.join(self.powers)}")
        print(f"Equipment: {', '.join(self.equipment) if self.equipment else 'None'}")
        print(f"Energy: {'🔵' * (self.energy_level // 20)} {self.energy_level}%")
        print(f"Health: {'❤' * (self.health // 20)} {self.health}%")
        print(f"Missions Completed: {self.missions_completed}")
        print(f"Hero ID: #{self.hero_id} in {self.universe}")
    
    def _str_(self):
        """String representation of the superhero"""
        return f"{self.name} ({self.secret_identity}) - {len(self.powers)} powers"
    
    def _del_(self):
        """Destructor - called when superhero is destroyed"""
        print(f"💥 {self.name} has retired from hero duties...")


# 🔥 INHERITANCE LAYER - Specialized Superheroes

class TechHero(Superhero):
    """
    A superhero who relies on technology and gadgets
    Inherits from Superhero class
    """
    
    def _init_(self, name, secret_identity, powers, tech_level, gadgets=None):
        # Call parent constructor
        super()._init_(name, secret_identity, powers)
        
        # TechHero specific attributes
        self.tech_level = tech_level  # 1-10 scale
        self.gadgets = gadgets if gadgets else []
        self.battery_level = 100
        self.upgrades_installed = 0
    
    def develop_gadget(self, gadget_name, complexity=5):
        """Develop a new technological gadget"""
        if self.tech_level >= complexity:
            self.gadgets.append(gadget_name)
            self.upgrades_installed += 1
            print(f"🔧 {self.name} developed: {gadget_name}!")
            return True
        else:
            print(f"❌ {self.name} needs higher tech level ({self.tech_level}/{complexity}) to develop {gadget_name}")
            return False
    
    def use_gadget(self, gadget_name):
        """Use a specific gadget"""
        if gadget_name in self.gadgets:
            battery_cost = 10
            if self.battery_level >= battery_cost:
                self.battery_level -= battery_cost
                print(f"📱 {self.name} uses {gadget_name}! Battery: {self.battery_level}%")
                return True
            else:
                print(f"🔋 {self.name}'s gadgets need recharging! Battery: {self.battery_level}%")
                return False
        else:
            print(f"❌ {self.name} doesn't have {gadget_name}")
            return False
    
    def recharge(self):
        """Recharge tech batteries"""
        self.battery_level = 100
        print(f"⚡ {self.name}'s gadgets are fully recharged!")
    
    # Override parent method
    def display_status(self):
        super().display_status()
        print(f"Tech Level: {'💻' * self.tech_level} ({self.tech_level}/10)")
        print(f"Battery: {self.battery_level}%")
        print(f"Gadgets: {', '.join(self.gadgets) if self.gadgets else 'None'}")
        print(f"Upgrades: {self.upgrades_installed}")


class MagicHero(Superhero):
    """
    A superhero who uses magical powers and spells
    Inherits from Superhero class
    """
    
    def _init_(self, name, secret_identity, powers, magic_affinity, mana=100):
        # Call parent constructor
        super()._init_(name, secret_identity, powers)
        
        # MagicHero specific attributes
        self.magic_affinity = magic_affinity  # Elemental type
        self.mana = mana
        self.spells_known = []
        self.familiar = None
    
    def learn_spell(self, spell_name, mana_cost=20):
        """Learn a new magical spell"""
        if self.mana >= mana_cost:
            self.spells_known.append(spell_name)
            self.mana -= mana_cost
            print(f"📖 {self.name} learned: {spell_name}! Mana: {self.mana}")
            return True
        else:
            print(f"💫 {self.name} doesn't have enough mana to learn {spell_name}")
            return False
    
    def cast_spell(self, spell_name):
        """Cast a magical spell"""
        if spell_name in self.spells_known:
            print(f"✨ {self.name} casts {spell_name} with {self.magic_affinity} affinity!")
            return True
        else:
            print(f"❌ {self.name} doesn't know the spell: {spell_name}")
            return False
    
    def summon_familiar(self, familiar_name):
        """Summon a magical familiar"""
        self.familiar = familiar_name
        print(f"🐾 {self.name} summons {familiar_name} as their familiar!")
    
    # Override parent method
    def use_power(self, power_index=0):
        """Magic heroes use mana instead of energy for powers"""
        if self.mana <= 10:
            print(f"💫 {self.name} is out of mana! Mana: {self.mana}")
            return False
        
        if power_index < len(self.powers):
            power = self.powers[power_index]
            mana_cost = 15
            self.mana -= mana_cost
            print(f"✨ {self.name} channels {power} using {self.magic_affinity} magic! Mana: {self.mana} (-{mana_cost})")
            return True
        return False
    
    def display_status(self):
        super().display_status()
        print(f"Magic Affinity: {self.magic_affinity}")
        print(f"Mana: {'🔮' * (self.mana // 20)} {self.mana}%")
        print(f"Spells: {', '.join(self.spells_known) if self.spells_known else 'None'}")
        print(f"Familiar: {self.familiar if self.familiar else 'None'}")


# 🎯 DEMONSTRATION OF CLASS FUNCTIONALITY

def demonstrate_superhero_class():
    print("🏗 ASSIGNMENT 1: SUPERHERO CLASS DEMONSTRATION")
    print("=" * 60)
    
    # Create regular superhero
    print("\n1. 🦸 Creating Basic Superhero:")
    superman = Superhero(
        name="Superman", 
        secret_identity="Clark Kent",
        powers=["Flight", "Super Strength", "Heat Vision", "X-Ray Vision"],
        energy_level=95,
        health=100
    )
    
    superman.transform()
    superman.use_power(0)  # Flight
    superman.add_equipment("Cape")
    superman.complete_mission("Save Metropolis", "hard")
    superman.display_status()
    
    # Create Tech Hero
    print("\n2. 💻 Creating Tech Hero:")
    iron_man = TechHero(
        name="Iron Man",
        secret_identity="Tony Stark", 
        powers=["Powered Armor", "AI Assistant", "Weapons Systems"],
        tech_level=9,
        gadgets=["Repulsor Rays", "Arc Reactor"]
    )
    
    iron_man.transform()
    iron_man.develop_gadget("J.A.R.V.I.S. AI")
    iron_man.use_gadget("Repulsor Rays")
    iron_man.complete_mission("Defeat Whiplash", "medium")
    iron_man.display_status()
    
    # Create Magic Hero
    print("\n3. 🔮 Creating Magic Hero:")
    dr_strange = MagicHero(
        name="Doctor Strange", 
        secret_identity="Stephen Strange",
        powers=["Mystic Arts", "Time Manipulation", "Astral Projection"],
        magic_affinity="Eldritch",
        mana=85
    )
    
    dr_strange.transform()
    dr_strange.learn_spell("Shield of the Seraphim")
    dr_strange.learn_spell("Crimson Bands of Cyttorak")
    dr_strange.summon_familiar("Cloak of Levitation")
    dr_strange.cast_spell("Shield of the Seraphim")
    dr_strange.complete_mission("Protect Sanctum Sanctorum", "hard")
    dr_strange.display_status()
    
    # Demonstrate polymorphism
    print("\n4. 🔄 POLYMORPHISM DEMONSTRATION:")
    heroes = [superman, iron_man, dr_strange]
    
    for hero in heroes:
        print(f"\n{hero.name} using powers:")
        hero.use_power(0)  # Each hero uses power differently!
    
    print(f"\n📊 Total heroes created: {Superhero.total_heroes}")


if __name__ == "__main__":
    demonstrate_superhero_class()