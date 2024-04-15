def shunting_yard(expression):
    precedence = {'+': 1, '*': 2, '-': 3}  
    expression = expression.replace(' ','')
    final_string = ""
    
    output = []  
    operators = []  
    
    
    for token in expression:
        if token.isalpha():
            output.append(token)  
        elif token in precedence:  
            while operators and precedence.get(operators[-1], 0) >= precedence[token]:
                output.append(operators.pop())  
            operators.append(token)  
        elif token == '(':
            operators.append(token)  
        elif token == ')':
            while operators and operators[-1] != '(':
                output.append(operators.pop())  
            operators.pop()  
    
    while operators:
        output.append(operators.pop())  
        
    for i in range(len(output)):
        final_string = final_string + output[i] + ''
    
    return final_string  

"""---------------------------------------------------------------"""
def generate_truth_table(postfix_expression):
    postfix_expression = postfix_expression.replace(' ','')
    operators = set(['+', '-', '*'])
    stack = []
    headers = []
    values = []
    nb_variable = 0
    operand_index = []
    reorder_column_index = []
    list_tmp_values = []
    list_tmp_headers = []
    
    for token in postfix_expression:
        
        if token not in operators:
            stack.append(token)
            
            p = 0
            while p < len(headers):
                if token == headers[p]:
                    break
                
                p = p + 1
            
            if p == len(headers) or len(headers) == 0:
                headers.append(token)               
                nb_variable = nb_variable + 1
                quantity_to_add = int((2 ** nb_variable) / 2)
                new_list_values = []
                
                for i in range(quantity_to_add):
                    new_list_values.append(0)
                for i in range(quantity_to_add):
                    new_list_values.append(1)
                    
                if values:
                    for sub_list in values:
                        sub_list.extend(sub_list)
                        
                values.append(new_list_values)
             
        elif token == '-':
            operand = stack.pop()
            operand_index = -1
            expression = f"-({operand})"
            stack.append(expression)
            i = 0
            
            while i < len(headers):
                if operand == headers[i]:
                    operand_index = i
                    break
                
                i = i + 1
            
            headers.append(expression)
            sub_list = []
            
            for i in range(2 ** nb_variable):
                element = 0 if values[operand_index][i] else 1
                sub_list.append(element)
                
            values.append(sub_list)
            
        else:
            operand2 = stack.pop()
            operand1 = stack.pop()
            expression = f"({operand1} {token} {operand2})"
            stack.append(expression)
            p = 0
            operand_index = []
            
            while p < len(headers):
                if operand1 == headers[p]:
                    operand_index.append(p)
                    break
                
                p = p + 1
                
            if p == len(headers):
                operand_index.append(len(headers))
                headers.append(operand1)
                
            p = 0
                
            while p < len(headers):
                if operand2 == headers[p]:
                    operand_index.append(p)
                    break
                
                p = p + 1
                
            if p == len(headers):
                operand_index.append(len(headers))
                headers.append(operand2)
                
            headers.append(expression)
            
            sub_list = []
            
            for i in range(2 ** nb_variable):
                element = 0
                if token == '+':
                    element = values[operand_index[0]][i] or values[operand_index[1]][i]
                else:
                    element = values[operand_index[0]][i] and values[operand_index[1]][i]
                sub_list.append(element)
                    
            values.append(sub_list)  

    for i in range(len(headers)):
        if len(headers[i]) == 1:
            reorder_column_index.append(i)
            tmp = headers[i]
            list_tmp_headers.append(tmp)
            tmp = values[i]
            list_tmp_values.append(tmp)
            

    for i in range(len(reorder_column_index)):
        headers.insert(i, list_tmp_headers[len(reorder_column_index) - (i + 1)])
        values.insert(i, list_tmp_values[len(reorder_column_index) - (i + 1)])
    
    for i in range(len(reorder_column_index)):
        values.pop(len(reorder_column_index) + reorder_column_index[i])
        headers.pop(len(reorder_column_index) + reorder_column_index[i])
        
        for j in range(len(reorder_column_index)):
            if reorder_column_index[j] > reorder_column_index[i]:
                reorder_column_index[j] = reorder_column_index[j] - 1
                
    print("nombre variable N = ", nb_variable)
    values = [headers] + values
    
    # for lst in values:
    #     print(lst)
    #     print()
        
    return values
"""---------------------------------------------------------------"""
def print_table(result):
    width_column = []
    table = ''
    separator = ''
    
    for i in range(len(result[0])):
        width_column.append(len(result[0][i]))

        table = table + f"| {result[0][i]} "
        
        if i == len(result[0]) - 1:
            table = table + f"|\n"
    
    for i in range(len(width_column)):
        separator = separator + '+'
        
        for j in range(width_column[i] + 2):
            separator = separator + '-'
            
        if i == len(width_column) - 1:
            separator = separator + '+\n'
            
    table = separator + table + separator
    
    for i in range(len(result[1])):
        for k in range(1, len(result)):            
            table = table + f"| {result[k][i]}"

            for j in range(width_column[k - 1]):
                table = table + ' '

            if k == len(result):
                table = table + f"|\n"
        table = table + f"|\n"
            
    table = table + separator
    
    print(table)
"""---------------------------------------------------------------"""    
def to_canonic_form(result, number):
    expression = ''
    variables = []
    index_variable = []
    sub_list = []
    tmp = ''
    condition = -1
    first_operator = ''
    second_operator = ''
    
    if number == 1:
        condition = 1
        first_operator = '*'
        second_operator = '+'
    elif number == 2:
        condition = 0
        first_operator = '+'
        second_operator = '*'
        
    for i in range(len(result[0])):
        if len(result[0][i]) == 1:
            variables.append(result[0][i])
            index_variable.append(i)
    
    for i in range(len(result[1])):
        if result[len(result) - 1][i] == condition:
            for j in range(len(index_variable)):
                if result[index_variable[j] + 1][i] == 1:
                    sub_list.append(variables[j])
                else:
                    sub_list.append(f"-({variables[j]})")
            
            for j in range(len(sub_list)):
                if j == 0:
                    tmp = sub_list[j] + expression
                else:
                    tmp = f"{sub_list[j]} {first_operator} {tmp}"
            
            
            expression = f") {second_operator} ({tmp}"
            sub_list = []
            tmp = ''
    
    
    for i in range(3, len(expression)):
        tmp = tmp + expression[i]
    
    tmp = tmp + ')'
    
    return tmp

"""---------------------------------------------------------------"""

# dynamic_expression = "A*-C*(A+B)" # B*-A+-(B+A) +C
print("Liser d'abord le readme.md s'il vous plaît avant d'utiliser\n")
print("Pas la peine d'entrer le nombre de variables, le programme va les compter pour vous")
dynamic_expression = input("Entrer votre fonction logique : ")
truth_table = generate_truth_table(shunting_yard(dynamic_expression))

print_table(truth_table)

print("Première forme canonique : ", to_canonic_form(truth_table, 1))
print("Deuxième forme canonique : ", to_canonic_form(truth_table, 2))