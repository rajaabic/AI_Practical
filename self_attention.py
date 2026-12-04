#Learns the relationship between tokens.
# Self-attention allows every token to look at other tokens in the SAME input sequence.
#In self-attention, Q, K and V all come from the same input X.
#Create Query, Key and Value
# Q = XW_Q
# K = XW_K
# V = XW_V

#QUERY
import math
Q=[
    [1,0],
    [0,1],
    [1,1]
]
#KEYS
K=[
    [1,0],
    [0,1],
    [1,1]
]
#values
V=[
    [10,0],
    [20,0],
    [30,30]
]

 #CALCULATE QK TRANFORMATION-Similarity
# Score = QKᵀ
# Each Query is compared with every Key.
# This tells us which tokens are important to each other.

scores=[]
for q in Q:
    row=[]
    for k in K:
        dot_product=q[0]*k[0]+q[1]*k[1]
        row.append(dot_product)
    scores.append(row)
print(scores)

# Scale - Scale the Scores
# ScaledScore = QKᵀ / √dₖ
# Scaling prevents very large values before softmax.

d_k=2
scaled_scores=[]
for row in scores:
    scaled_row=[]
    for score in row:
        scaled_row.append(score/math.sqrt(d_k))
    scaled_scores.append(scaled_row)
print("scaled scores:")
for row in scaled_scores:
    print(row)

#softmax- Convert Scores into Attention Weights
# AttentionWeights = softmax(QKᵀ / √dₖ)
# Softmax converts the scores into weights.

attention_weights=[]
for row in scaled_scores:
    exp_values=[]
    for value in row:
        exp_values.append(math.exp(value))
    total=sum(exp_values)
    weights=[]
    for value in exp_values:
        weights.append(value/total)
    attention_weights.append(weights)
print("attention weights:")
for row in attention_weights:
    print(row)

#Weighted values- Calculate Self-Attention Output
# SelfAttention(X) = softmax(QKᵀ / √dₖ)V
#The model uses the attention weights to take useful information from V.

outputs=[]
for weights in attention_weights:
    output=[0,0]
    for i in range(3):
        output[0]+=weights[i]*V[i][0]
        output[1]+=weights[i]*V[i][1]
    outputs.append(output)
print("Attention outputs:")
for row in outputs:
    print(row)


