import numpy as np 
a = np.random.randint(1,100,15)
b=np.random.randint(1,100,24).reshape(6,4)


#sort:return array in sort form
# print(a)
# print(np.sort(a))
# print(np.sort(a)[::-1])
# print(b)
# print(np.sort(b))
# print(np.sort(b,axis=0))


#append:add item at end to given axis
# print(a)
# print(np.append(a,200))
# print(b)
# print(np.append(b,np.ones((b.shape[0],1)),axis=1))


#concatenate:concatenate a sequence of array
c=np.arange(6).reshape(2,3)
d=np.arange(6,12).reshape(2,3)
# print(np.concatenate((c,d),axis=0))
# print(np.concatenate((c,d),axis=1))


#unique:remove duplicate
# e= np.array([1,2,2,3,3,3,4,4,4,4])
# print(np.unique(e))
# values, counts = np.unique(e,return_counts=True)
# print(values)
# print(counts)


#expand-dims:we can get expanded dim of array 1d->2d
# print(np.expand_dims(a,axis=0))
# print(np.expand_dims(a,axis=0).shape)
# print(np.expand_dims(a,axis=1))
# print(np.expand_dims(a,axis=1).shape)


#where:return index of element where the condtn is satisfied
# print(a)
#find all indces with vlaue greter than 50
# print(np.where(a>50))


#replcae all value gretaor than 50 with 0
# print(np.where(condt,true,false))
# print(np.where(a>50,0,a))
# print(np.where(a%2==0,0,a))


#argmax find index of max element
# print(a)
# print(np.argmax(a))
# print(b)
# print(np.argmax(b,axis=1))
# print(np.argmax(b,axis=0))


#argmax find index of min element
# print(a)
# print(np.argmin(a))
# print(b)
# print(np.argmin(b,axis=1))
# print(np.argmin(b,axis=0))


#cumsum:when we want to compute the compulative sum
# print(a)
# print(np.cumsum(a))
# print(b)
# print(np.cumsum(b))
# print(np.cumsum(b,axis=1))
# print(np.cumsum(b,axis=0))


#cumprod:when we want to compute the compulative prod
# print(a)
# print(np.cumprod(a))
# print(b)
# print(np.cumprod(b))
# print(np.cumprod(b,axis=1))
# print(np.cumprod(b,axis=0))


#percentile:
# print(a)
# print(np.percentile(a,100))
# print(np.percentile(a,0))
# print(np.percentile(a,50))
# print(np.median(a))


#histogram:
# print(a)
# print(np.histogram(a,bins=[0,10,20,30,40,50,60,70,80,90]))


#correlation coefficents btw 0 and 1
# salary = np.array([2000,4000,2500,3500,6000])
# sexp = np.array([1,4,2,4,3])
# print(np.corrcoef(salary,sexp))


#isin: check multiple element  in array
# print(a)
# items=[10,20,24,45,45,345,100]
# print(np.isin(a,items))
# print(a[np.isin(a,items)])


#flip:reverse the array
# print(a)
# print(np.flip(a))
# print(b)
# print(np.flip(b))
# print(np.flip(b,axis=1))
# print(np.flip(b,axis=0))


#put:want to change elements
# print(a)
# print(np.put(a,[0,1],[110,530]))
# print(a)


#delete: return new arra delete subarray
# print(a)
# print(np.delete(a,1))
# print(np.delete(a,[0,2,4]))


#clip: put element in range:
# print(a)
# print(np.clip(a,a_min=25,a_max=75))


#nonzero:
print(a)
print(np.nonzero(a))