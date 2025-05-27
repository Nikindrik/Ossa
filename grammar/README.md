## 📜 Grammar Specifications

### **Lexical Rules**
- **Identifiers**: `[a-zA-Z][a-zA-Z0-9_]*`  
- **Numbers**: `[0-9]+`  
- **Keywords**: `program`, `var`, `begin`, `end`, `if`, `then`, `else`, `while`, `do`, `read`, `write`, `int`, `bool`, `true`, `false`  
- **Operators**:  
  - Relational: `>`, `<`, `>=`, `<=`, `=`, `!=`  
  - Additive: `+`, `-`, `or`  
  - Multiplicative: `*`, `/`, `and`  
  - Unary: `not`  

### **Syntax Rules (BNF)**
```bnf
<program>    ::= "program" "var" <declaration> "begin" <statement> { ";" <statement> } "end"
<declaration>::= <identifier> { "," <identifier> } ":" <type>
<type>       ::= "int" | "bool"
<statement>  ::= <compound> | <assignment> | <conditional> | <loop> | <input> | <output>
<compound>   ::= "begin" <statement> { ";" <statement> } "end"
<assignment> ::= <identifier> ":=" <expression>
<conditional>::= "if" <expression> "then" <statement> [ "else" <statement> ]
<loop>       ::= "while" <expression> "do" <statement>
<input>      ::= "read(" <identifier> ")"
<output>     ::= "write(" <expression> ")"

<expression> ::= <operand> { <rel_op> <operand> }
<operand>    ::= <term> { <add_op> <term> }
<term>       ::= <factor> { <mul_op> <factor> }
<factor>     ::= <identifier> | <number> | <boolean> | <unary_op> <factor> | "(" <expression> ")"
<boolean>    ::= "true" | "false"
<identifier> ::= <letter> { <letter> | <digit> }
<number>     ::= <digit> { <digit> }
<letter>     ::= [a-zA-Z]
<digit>      ::= [0-9]

(* Operators *)
<rel_op>     ::= ">" | "<" | ">=" | "<=" | "=" | "!="
<add_op>     ::= "+" | "-" | "or"
<mul_op>     ::= "*" | "/" | "and"
<unary_op>   ::= "not"
```

### **Semantic Checks**
- Variable declaration before use.  
- Type consistency (e.g., no `int + bool`).  
- Scope validation (no duplicate declarations).  

For full details, see `grammar/` directory.  

---

### Key Notes:
1. **Terminals** are in quotes (e.g., `"if"`), **non-terminals** in `<angle_brackets>`.  
2. `{ ... }` denotes 0+ repetitions, `[ ... ]` optional parts.  
3. Operator precedence: Unary > Multiplicative > Additive > Relational.  
