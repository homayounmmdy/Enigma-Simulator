import pickle 

f = open("./todays_rotors_state.enigma", 'rb')
r1,r2,r3 = pickle.load(f)
f.close()

print(r1,r2,r3)