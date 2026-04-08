import math
from math import gcd
from functools import reduce


def add_up(P, Q, a, p):

    if P == (None, None):
        return Q
    if Q == (None, None):
        return P
    if P == (None, None) and Q == (None, None):
        return (None, None)
    if P[1] == 0 and Q[1] == 0 and P[0]%p == Q[0]%p:
        return (None, None)

    if P == Q or (P[0]%p == Q[0]%p and P[1]% p == Q[1]%p):
        
        part1_of_xy = (3*(P[0]**2) + a) % p

        
        part2_of_xy = (2*P[1]) % p
    
        
        x = ((part1_of_xy * pow(part2_of_xy, -1, p))**2 - 2*P[0]) % p
        
        y = ((part1_of_xy * pow(part2_of_xy, -1, p))*(P[0] - x) - P[1]) % p
        
        C = (int(x), int(y))
        return C
    
    else:

        if P[0] % p == Q[0] % p and P[1] % p == -Q[1] % p:
            C = (None, None) 
            return C
        else:
            
            part1_of_xy = (Q[1] - P[1]) % p
            part2_of_xy = (Q[0] - P[0]) % p

            x = (((part1_of_xy * pow(part2_of_xy, -1, p)))**2 - P[0] - Q[0]) % p
            y = (((part1_of_xy * pow(part2_of_xy, -1, p)))*(P[0] - x) - P[1]) % p
            C = (int(x), int(y))
            return C        


def multiply(P, k, a, p):
    result = (None, None)
    while k > 0:
        if k % 2 == 1:
            result = add_up(result, P, a, p)
        k = k//2
        P = add_up(P, P, a, p)   
    return result


   
def inverse_point(P):
    if P == (None, None):
        return P
    else:
        x = P[0]
        y = -P[1]
        inv_P = (x, y)
        return inv_P

def primfacs(n):
   i = 2
   primfac = []
   while i * i <= n:
       while n % i == 0:
           primfac.append(i)
           n = n // i
       i = i + 1
   if n > 1:
       primfac.append(n)
   return primfac
    

def big_small_step(p, a, P):
      
    Q = multiply(P, (p+1), a, p)

    m = math.ceil(p**(1/4))
    arr_of_jP = []
    for j in range (0, m+1): 
        new_point = multiply(P, j, a, p)
        arr_of_jP.append(new_point)
    
    two_m_P = multiply(P, 2*m, a, p)

    flag = False
    for i in range (0, m+1):
        two_m_k_P_neg = inverse_point(multiply(two_m_P, i, a, p))
        
        two_m_k_P = multiply(two_m_P, i, a, p)
        
        cur_point_neg = add_up(Q, two_m_k_P_neg, a, p)
        
        cur_point = add_up(Q, two_m_k_P, a, p)
                
        for point in arr_of_jP:
            
            if cur_point_neg == (None, None) and point == (None, None):
                l = - arr_of_jP.index(point)
                k = -i
                flag = True
                break

            if cur_point == (None, None) and point == (None, None):
                l = - arr_of_jP.index(point)
                k = -i
                flag = True
                break

            if cur_point == (None, None) and cur_point_neg == (None, None) and point != (None, None):
                
                continue 
                

            if point == (None, None) and cur_point != (None, None) and cur_point_neg != (None, None):
                
                continue              

            if cur_point_neg == point or cur_point_neg[0] % p == point[0] % p and cur_point_neg[1] % p == point[1] % p:
                l = - arr_of_jP.index(point)
                k = -i
                flag = True
                break

            if cur_point_neg[0] % p == point[0] % p and cur_point_neg[1] % p == - point[1] % p:
                l = arr_of_jP.index(point)
                k = -i
                flag = True
                break
            if cur_point == point or cur_point[0] % p == point[0] % p and cur_point[1] % p == point[1] % p:
                l = - arr_of_jP.index(point)
                k = i
                flag = True
                break
            if cur_point[0] % p == point[0] % p and cur_point[1] % p == - point[1] % p:
                l = arr_of_jP.index(point)
                k = i
                flag = True
                break
        if flag:
            break  

    M = p + 1 + 2*m*k + l  

    O_point = 0
    while O_point != M:
        p1p2__pr = set(primfacs(M))      
        for pi in p1p2__pr:
            number = M//pi 
            C = multiply(P, number, a, p)
            if C == (None, None):
                M = number
                break   
            else:
                O_point = M
                
    return {P: M}   

def lcm(numbers):
    return reduce((lambda x, y: int(x * y / gcd(x, y))), numbers)       
        
def ec_build(p, a, b):
    field = []
    ec = [0]

    for i in range (-(p-1)//2, (p-1)//2+1):
        field.append(i) 
    
    squar_val = {}

    for key in range (0, (p-1)//2+1):
        squar_val[key] = (key**2)%p    
    
    if p < 100:

        for i in range (len(field)):
            y_2 = (field[i]**3 + a*field[i] + b)%p
            
            for key, value in squar_val.items():

                if value == y_2:
                    y = key
                    ec.append((field[i], y))

                    if y != 0:
                        ec.append((field[i], -y))      
                
        ec_power = len(ec)
        print(f'Группа точек эллиптической кривой: {ec}')      
        print(f'Её порядок: {ec_power}')  

    else:
        rand_points = []
        dict_of_O = {}

        lower_limit = math.ceil(p + 1 - 2*(p**(1/2)))
        higher_limit = math.ceil(p + 1 + 2*(p**(1/2)))

        for i in range (500, 650, 2):
            y_2 = (field[i]**3 + a*field[i] + b)%p
            
            for key, value in squar_val.items():

                if value == y_2:
                    y = key
                    rand_points.append((field[i], y))

                    if y != 0:
                        rand_points.append((field[i], -y))

        for point in rand_points:
            O_point = big_small_step(p, a, point)
            dict_of_O.update(O_point)
  

        list_of_orders = list(dict_of_O.values())
        order_lcm = lcm(list_of_orders)
        
        
        for N in range(lower_limit, higher_limit):
            tail = N % order_lcm
            if tail == 0:
                ec_power = N
                break

        for P, order in dict_of_O.items():
            if order == ec_power:
                making_elem = P
                break

        for i in range (1, 90):
            new_P = multiply(making_elem, i, a, p)
            ec.append(new_P)
        

        ec_for_user = ec[:30] + ['элементы скрыты, т.к. их очень много'] + ec[-30:]    

        print(f'Группа точек эллиптической кривой: {ec_for_user}')
        print(f'Её порядок: {ec_power}')           
    return ec_power    
    

def ec_build_for_subgroups(p, a, b):
    field = []
    ec = [0]

    for i in range (-(p-1)//2, (p-1)//2+1):
        field.append(i) 
    
    squar_val = {}

    for key in range (0, (p-1)//2+1):
        squar_val[key] = (key**2)%p    
    
    if p < 50:

        for i in range (len(field)):
            y_2 = (field[i]**3 + a*field[i] + b)%p
            
            for key, value in squar_val.items():

                if value == y_2:
                    y = key
                    ec.append((field[i], y))

                    if y != 0:
                        ec.append((field[i], -y))             
                
        ec_power = len(ec)
        
        ec_for_search = ec[1:]
        
         
        for point in ec_for_search:
            for k in range (1, ec_power+1):
                cur_point = multiply(point, k, a, p)
                if cur_point == (None, None) and k != ec_power:
                    break
                if cur_point == (None, None) and k == ec_power:
                    making_elem = point

    else:
        rand_points = []
        dict_of_O = {}

        lower_limit = math.ceil(p + 1 - 2*(p**(1/2)))
        higher_limit = math.ceil(p + 1 + 2*(p**(1/2)))

        for i in range (1, 10, 2):
            y_2 = (field[i]**3 + a*field[i] + b)%p
            
            for key, value in squar_val.items():

                if value == y_2:
                    y = key
                    rand_points.append((field[i], y))

                    if y != 0:
                        rand_points.append((field[i], -y))

        for point in rand_points:
            O_point = big_small_step(p, a, point)
            dict_of_O.update(O_point)
  

        list_of_orders = list(dict_of_O.values())
        order_lcm = lcm(list_of_orders)
        
        
        for N in range(lower_limit, higher_limit):
            tail = N % order_lcm
            if tail == 0:
                ec_power = N
                break

        for P, order in dict_of_O.items():
            if order == ec_power:
                making_elem = P
                break

    return making_elem


def subgroups(ec_power, p, a, b):

    making_elem = ec_build_for_subgroups(p, a, b)
    prime_factors_ec_power = set(primfacs(ec_power))
    deg_of_points = [i for i in range(1, ec_power)]
    dict_of_degrees = {}
    for factor in prime_factors_ec_power:
        dict_of_degrees[factor] = []

    for degree in deg_of_points:      
        O_point = lcm([degree, ec_power])//degree

        if O_point in prime_factors_ec_power:
                    dict_of_degrees[O_point] += [degree]

    elem_of_subgroup = [0]            

    for order, degree in dict_of_degrees.items():
        for x in degree:
            point = multiply(making_elem, x, a, p)
            elem_of_subgroup.append(point)
        print(f'Подгруппа порядка {order}: {elem_of_subgroup}') 
        elem_of_subgroup = [0]   


                
   
