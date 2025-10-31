import math
import matplotlib.pyplot as plt
import main
# loop through each neuron index and run sim with only 1 pertubation
neuron_index = [i**2 for i in range(2,15)]
print(neuron_index)
max_neuron_hebbian = []
max_neuron_storkey = []
#Kmax = 0.14 sidelength^2
#theoretical_hebbian_max = [0.14 * i for i in neuron_index]
# actually its n/log2n
theoretical_hebbian_max = [i / (math.log(i,2)) for i in neuron_index]
theoretical_storkey_max = [i / math.sqrt(math.log(i, math.e)) for i in neuron_index]

#find hamming distnace = 0?
# scrambles n square in the given picture

    
for i in range(len(neuron_index)):
    total_counter = 0
    runs = 50
    cur_neuron = int(math.sqrt(neuron_index[i]))
    print(cur_neuron)
    for j in range(runs):
        counter = 0
        while(main.run_sim_one(cur_neuron, counter,'h')):
            counter += 1
        total_counter += counter
    max_neuron_hebbian.append(total_counter/runs)

for i in range(len(neuron_index)):
    total_counter = 0
    runs = 50
    cur_neuron = int(math.sqrt(neuron_index[i]))
    print(cur_neuron)
    for j in range(runs):
        counter = 0
        while(main.run_sim_one(cur_neuron, counter,'s')):
            counter += 1
        total_counter += counter
    max_neuron_storkey.append(total_counter/runs)


fig, ax = plt.subplots()

ax.plot()


plt.figure(figsize=(10, 8))

ax.set_xlabel('Neurons')
ax.set_ylabel('Count')
ax.set_title('Max Image Capacity for One Pertubation')

#plots hebbian learning
ax.plot(neuron_index,max_neuron_hebbian,label = 'Observed Hebbian Max')
ax.plot(neuron_index,theoretical_hebbian_max, label = 'Theoretical Hebbian Max')

t = [i * .18 for i in neuron_index]
#plots storkey learning
ax.plot(neuron_index,max_neuron_storkey,label = 'Observed Hebbian Max')
#ax.plot(neuron_index,theoretical_storkey_max, label = 'Theoretical Hebbian Max')


plt.show()