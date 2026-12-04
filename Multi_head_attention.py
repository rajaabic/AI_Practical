# COMPLETE IDEA:
#
# Input X
#    ↓
# Create Q, K, V for each head
#    ↓
# Attention in each head
#    ↓
# Head₁, Head₂, ..., Headₕ
#    ↓
# Concatenate
#    ↓
# Multiply by W_O
#    ↓
# Multi-Head Attention Output

# Create Q, K and V for each head
# Qᵢ = XWᵢ^Q
# Kᵢ = XWᵢ^K
# Vᵢ = XWᵢ^V
# Each head has its own Q, K and V projections.

import math
#head1
Q1=[
    [1,0],
    [0,1]

]
K1=[
    [1,0],
    [0,1]
]
V1=[
    [10,0],
    [0,20]
]
#head2
Q2=[
    [1,1],
    [1,0]
]
K2=[
    [1,0],
    [1,1]
]
V2=[
    [30,30],
    [40,40]
]

#Attention for each head
# Headᵢ = softmax(QᵢKᵢᵀ / √dₖ)Vᵢ
# Each head performs its own attention operation.
# Different heads can learn different relationships between tokens.

#step: 1 QK TRANSFORMATION / score calculation

def attention(Q,K,V):
    scores=[]
    for q in Q:
        row=[]
        for k in K:
            dot_product=q[0]*k[0]+q[1]*k[1]
            row.append(dot_product)
        scores.append(row)
    print("scores:")
    for row in scores:
        print(row)
#head1=attention(Q1,K1,V1)
#head2=attention(Q2,K2,V2)

#step2: scaling calculation finding root of d_k
    d_k=2
    scaled_scores=[]
    for row in scores:
     scaled_row=[]
     for score in row:
        scaled_row.append(score/math.sqrt(d_k))
     scaled_scores.append(scaled_row)
    print("scaled_scores:")
    for row in scaled_scores:
        print(row)

#step3 softmax e^xi/sum(e^x)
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
    print("Attention_weights:")
    for row in attention_weights: 
        print(row)

#step 4: multiply attention weights*V

    outputs=[]
    for weights in attention_weights:
        output=[0,0]
        for i in range(len(V)):
            output[0]+=weights[i]*V[i][0]
            output[1]+=weights[i]*V[i][1]
        outputs.append(output)
    print("ATTENTION OUTPUT:")
    for row in outputs:
        print(row)
    return outputs

head1=attention(Q1,K1,V1)
head2=attention(Q2,K2,V2)

# Concatenate the heads
# Concat(Head₁, Head₂, ..., Headₕ)
# The outputs of all heads are joined together.

#Step 8: concatenate the heads

concatenated=[]
for i in range(len(head1)):
    row=head1[i]+head2[i]
    concatenated.append(row)
print("concatenated:")
for row in concatenated:
    print(row)

 #Output Projection
# MultiHead(Q,K,V) = Concat(Head₁,...,Headₕ)W_O
# W_O combines the information from all heads and projects it into the required output dimension.

#step 9: Multiply by w_0
W_0=[
    [1,0],
    [0,1],
    [1,0],
    [0,1]
]
final_output=[]
for row in concatenated:
    output=[0,0]
    for i in range(len(row)):
        output[0]+=row[i]*W_0[i][0]
        output[1]+=row[i]*W_0[i][1]
    final_output.append(output)
print("Final MUlti-head attention output: ")
for row in final_output:
    print(row)








