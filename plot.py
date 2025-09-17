import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import sys

df = pd.read_json(sys.argv[1], lines=True)
# blocks = df.groupby('msg').get_group("Validating incoming gossip block message").dropna(axis=1, how='all').apply(lambda y: y.apply(lambda x: x['value'] if type(x) == dict else x))

# ax = sns.histplot(blocks, x='decompressed', log_scale=(False,True))
# ax.set(xlabel='block size (uncompressed) [bytes]',
#        ylabel='occurances',
#        title='Block size distribution')
# #plt.show()
# plt.savefig('block_size_distribution.png')

# blocks['compratio'] = blocks['decompressed']/blocks['len']
# ax = sns.scatterplot(blocks, x='decompressed', y='compratio').set(xscale="log")
# plt.xlabel('block size (uncompressed) [bytes]')
# plt.ylabel('compression ratio')
# plt.title('Block compression')
# #plt.show()
# plt.savefig('block_compression.png')

# ax = sns.scatterplot(blocks, x='len', y='receiveDelay').set(yscale="log", xscale="log")
# plt.xlabel('block size (compressed) [bytes]')
# plt.ylabel('Reception Delay [ns]')
# plt.title('Block reception delay for different sized blocks')
# #plt.show()
# plt.savefig('block_reception_delay.png')

# ax = sns.displot(blocks, kind="ecdf", x="receiveDelay").set(xscale="log")
# plt.ylabel('CDF: portion of blocks received before given delay')
# plt.xlabel('Reception Delay [ns]')
# plt.title('CDF: Block reception delay')
# #plt.show()
# plt.savefig('block_reception_delay_cdf.png')

attestations = df.groupby('msg').get_group("Attestation received").dropna(axis=1, how='all')
#.apply(lambda y: y.apply(lambda x: x['value'] if type(x) == dict else x))
print(attestations)
print(attestations.delay.describe())
print(attestations.delay)

# convert subnet_id to int
attestations['subnet_id'] = attestations['subnet_id'].astype(int)

# convert wallSlot to int
attestations['wallSlot'] = attestations['wallSlot'].astype(int)

# convert delay to seconds
attestations['delay'] = attestations['delay'].apply(lambda x: x / 1e9)  # convert from ns to seconds

# rebase delay to slot start
attestations['delay'] += 4

# ax = sns.displot(attestations, kind="ecdf", x="delay",
#                  hue='subnet_id',
#                  row='wallSlot') #.set(xscale="log")
# plt.ylabel('CDF: portion of attestations received before given delay')
# plt.xlabel('Reception Delay [s]')
# plt.xlim(0, 10)
# # set x labels to be in seconds
# plt.xticks(ticks=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
# for axis in ax.axes.flat:
#     axis.tick_params(labelbottom=True)
# plt.title('CDF: Attestation reception delay')
# #plt.show()
# plt.savefig('attestation_reception_delay_per_slot_cdf.png')

ax = sns.displot(attestations, kind="ecdf", x="delay",
                 hue='wallSlot') #.set(xscale="log")
plt.ylabel('CDF: portion of attestations received before given delay')
plt.xlabel('Reception Delay [s]')
plt.xlim(0, 10)
# set x labels to be in seconds
plt.xticks(ticks=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
for axis in ax.axes.flat:
    axis.tick_params(labelbottom=True)
plt.title('CDF: Attestation reception delay')
#plt.show()
plt.savefig('attestation_reception_delay_hueSlot_cdf.png')

# select only those wallSlots, where the 1% quantile of the delay is at least 4 seconds
missedSlots = attestations.groupby('wallSlot').filter(lambda x: x['delay'].quantile(0.01) >= 4)
# missedSlots = attestations.groupby('wallSlot').filter(lambda x: x['delay'].min() >= 4)
print(missedSlots)

# select only attestations for missedSlots
missedAttestations = attestations[attestations['wallSlot'].isin(missedSlots['wallSlot'].unique())]

ax = sns.displot(missedAttestations, kind="ecdf", x="delay",
                 hue='wallSlot') #.set(xscale="log")
plt.ylabel('CDF: portion of attestations received before given delay')
plt.xlabel('Reception Delay [s]')
plt.xlim(0, 10)
# set x labels to be in seconds
plt.xticks(ticks=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
for axis in ax.axes.flat:
    axis.tick_params(labelbottom=True)
plt.title('CDF: Attestation reception delay, for missed slots')
#plt.show()
plt.savefig('missedSlot_attestation_reception_delay_hueSlot_cdf.png')
