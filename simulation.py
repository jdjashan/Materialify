def main():
# 1 = gold, 2 = silver, 3 = iron
    return

def run_main_sim(material,starting_mass,sim_time):
    results = []
    mass = starting_mass
    for i in range(sim_time):
        if material == 1:
            #Iodine - 131
            mass = starting_mass*(1/2)**(i/8.04)




        results.append({
            "mass": mass,
            "day": i
        })
    
    return results










if __name__ == "__main__":
    main()