% Luis Fonseca, Arianna Leitón

% Ingredientes 
carne(lomito).
carne(pollo).
carne(pescado).
carne(atun).
origen_animal(lomito).
origen_animal(pollo).
origen_animal(pescado).
origen_animal(atun).
origen_animal(leche).
origen_animal(mantequilla).
origen_animal(huevo).
origen_animal(miel).
origen_animal(queso).

% Platillos
carne_especial(lomito).
carne_especial(pollo).
carne_especial(pescado).
carne_especial(atun).
carne_especial(hongos).
acompanamiento_especial(papa).
acompanamiento_especial(hongos).
acompanamiento_especial(zucchini).
acompanamiento_especial(arroz).
ingredientes_base_especial([cebolla, sal, vinagre]).
ingredientes(pasta_basica, [pasta, oregano, tomate, aceite, sal]).
ingredientes(hongos_horno, [hongos, queso, mantequilla, sal]).
ingredientes(ensalada_cesar, [lechuga, tomate, sal, vinagre]).
ingredientes(helado, [miel, leche, fresas]).
ingredientes(especial(Carne, Acomp), Ingredientes) :-
    carne_especial(Carne),
    acompanamiento_especial(Acomp),
    ingredientes_base_especial(Base),
    append([Carne, Acomp], Base, Ingredientes).

% Clientes 
vegetariano(carlos).
vegano(angie).
alergico(israel, hongos).
intolerante_lacteos(emilia).

lacteo(leche).
lacteo(mantequilla).
lacteo(queso).
no_come(luis, pasta).
sin_restricciones(chiqui).


% Reglas
puede_comer_vegetariano(Ingrediente) :-
    \+ carne(Ingrediente).
puede_comer_vegano(Ingrediente) :-
    \+ origen_animal(Ingrediente).
puede_comer_alergico(Cliente, Ingrediente) :-
    alergico(Cliente, Alergeno),
    Ingrediente \= Alergeno.
puede_comer_alergico(Cliente, _) :-
    \+ alergico(Cliente, _).
puede_comer_sin_lacteos(Ingrediente) :-
    \+ lacteo(Ingrediente).

% Ver si un platillo contiene un ingrediente específico
contiene_ingrediente(Platillo, Ingrediente) :-
    ingredientes(Platillo, Lista),
    member(Ingrediente, Lista).

% Ver si un cliente puede comer un platillo
puede_comer_cliente(Cliente, Platillo) :-
    sin_restricciones(Cliente),
    ingredientes(Platillo, _).
puede_comer_cliente(Cliente, Platillo) :-
    vegetariano(Cliente),
    ingredientes(Platillo, Ingredientes),
    forall(member(Ing, Ingredientes), puede_comer_vegetariano(Ing)).
puede_comer_cliente(Cliente, Platillo) :-
    vegano(Cliente),
    ingredientes(Platillo, Ingredientes),
    forall(member(Ing, Ingredientes), puede_comer_vegano(Ing)).
puede_comer_cliente(Cliente, Platillo) :-
    alergico(Cliente, _),
    ingredientes(Platillo, Ingredientes),
    forall(member(Ing, Ingredientes), puede_comer_alergico(Cliente, Ing)).
puede_comer_cliente(Cliente, Platillo) :-
    intolerante_lacteos(Cliente),
    ingredientes(Platillo, Ingredientes),
    forall(member(Ing, Ingredientes), puede_comer_sin_lacteos(Ing)).
puede_comer_cliente(Cliente, Platillo) :-
    no_come(Cliente, Ingrediente_prohibido),
    ingredientes(Platillo, Ingredientes),
    \+ member(Ingrediente_prohibido, Ingredientes).

% Recomendar platillos para un cliente
platillos_para(Cliente, Platillo) :-
    ingredientes(Platillo, _),
    puede_comer_cliente(Cliente, Platillo).

% Buscar por ingrediente específico
platillo_con_ingrediente(Ingrediente, Platillo) :-
    ingredientes(Platillo, Lista),
    member(Ingrediente, Lista).

% Recomendar según la dieta
platillo_vegetariano(Platillo) :-
    ingredientes(Platillo, Ingredientes),
    forall(member(Ing, Ingredientes), puede_comer_vegetariano(Ing)).
platillo_vegano(Platillo) :-
    ingredientes(Platillo, Ingredientes),
    forall(member(Ing, Ingredientes), puede_comer_vegano(Ing)).
especial_vegetariano(Acomp, especial(hongos, Acomp)) :-
    acompanamiento_especial(Acomp).