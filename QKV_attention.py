import math
#QUERY
# Q = XW_Q
# Q represents what information a token is looking for

q=[1,0]

#KEYS
#K = XW_K
# K represents what information each token contains
# that can be matched with a Query

k1=[1,0]
k2=[0,1]

#VALUES
# V = XW_V
# V contains the actual information that will be taken
# after deciding how important each token is

v1=[10,20]
v2=[30,40]

#step 1: Dot products (similarity)- Score = QKᵀ
# This calculates how strongly each Query matches each Key

score1=q[0]*k1[0]+q[1]*k1[1]
score2=q[0]*k2[0]+q[1]*k2[1]
print("scores: ",score1, score2)

#step 2: Scale-ScaledScore = QKᵀ / √dₖ
# dₖ is the dimension of the Key vector.
# √dₖ prevents the scores from becoming too large.
d_k=2  #dimension of key k1,k2

scaled1=score1/math.sqrt(d_k)
scaled2=score2/math.sqrt(d_k)
print("scaled scores: ",scaled1, scaled2)

#step 3: Softmax
# softmax(xᵢ) = eˣⁱ / Σeˣʲ
# Softmax converts the scores into attention weights.
# The weights are between 0 and 1 and add up to 1.

e1=math.exp(scaled1)
e2=math.exp(scaled2)

#step 3.1: weight
#Scaled Dot-Product Attention
# Attention(Q,K,V) = softmax(QKᵀ / √dₖ)V
# This means:
# Q and K -> calculate importance
# Softmax -> convert importance into weights
# V -> use those weights to obtain the final information.

w1=e1/(e1+e2)
w2=e2/(e1+e2)
print("Attention weights:",w1,w2)

#step 5: weighted values
#Final Attention Output
# Output = AttentionWeights × V
# The final output is a weighted combination of the Values

op1=w1*v1[0]+w2*v2[0]
op2=w1*v1[1]+w2*v2[1]
print("Attention output: ",op1, op2)