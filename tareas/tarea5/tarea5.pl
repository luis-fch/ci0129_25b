% Luis Fonseca, Arianna Leitón

% Hechos
hombre(ruben).
hombre(david).
hombre(caleb).
hombre(luis).
hombre(samuel).
hombre(esteban).
hombre(mario).
hombre(pedro).
hombre(juan).
hombre(carlos).
mujer(andrea).
mujer(gabriela).
mujer(ariana).
mujer(ruth).
mujer(maria).
mujer(sofia).
mujer(laura).
mujer(ana).
mujer(carmen).

% Relaciones padre/madre (pom = padre o madre)
pom(pedro, luis).
pom(maria, luis).
pom(pedro, mario).
pom(maria, mario).
pom(juan, ruth).
pom(ana, ruth).
pom(juan, laura).
pom(ana, laura).
pom(luis, samuel).
pom(ruth, samuel).
pom(luis, esteban).
pom(ruth, esteban).
pom(mario, david).
pom(sofia, david).
pom(mario, andrea).
pom(sofia, andrea).
pom(laura, carlos).
pom(ruben, carlos).
pom(samuel, caleb).
pom(gabriela, caleb).
pom(david, ariana).
pom(andrea, ariana).

% Relaciones matrimoniales
casado(luis, ruth).
casado(ruth, luis).
casado(mario, sofia).
casado(sofia, mario).
casado(samuel, gabriela).
casado(gabriela, samuel).
casado(david, andrea).
casado(andrea, david).
casado(ruben, laura).
casado(laura, ruben).
casado(pedro, maria).
casado(maria, pedro).
casado(juan, ana).
casado(ana, juan).

% Reglas
papa(X, Y) :- pom(X, Y), hombre(X).
mama(X, Y) :- pom(X, Y), mujer(X).

% Hermanx (hermano o hermana)
hermanx(X, Y) :- 
    pom(Z, X), 
    pom(Z, Y), 
    X \= Y.
hermano(X, Y) :- hermanx(X, Y), hombre(X).
hermana(X, Y) :- hermanx(X, Y), mujer(X).

% Abuelx (abuelo o abuela)
abuelx(X, Y) :- 
    pom(X, Z), 
    pom(Z, Y).
abuelo(X, Y) :- abuelx(X, Y), hombre(X).
abuela(X, Y) :- abuelx(X, Y), mujer(X).

% Bisabuelx (bisabuelo o bisabuela)
bisabuelx(X, Y) :- 
    pom(X, Z), 
    pom(Z, W), 
    pom(W, Y).
bisabuelo(X, Y) :- bisabuelx(X, Y), hombre(X).
bisabuela(X, Y) :- bisabuelx(X, Y), mujer(X).

% Primx (primo o prima)
primx(X, Y) :- 
    pom(PadreX, X), 
    pom(PadreY, Y), 
    hermanx(PadreX, PadreY),
    X \= Y.
primo(X, Y) :- primx(X, Y), hombre(X).
prima(X, Y) :- primx(X, Y), mujer(X).

% PrimxSegundo (primo/a segundo)
primx_segundo(X, Y) :- 
    abuelx(AbueloX, X), 
    abuelx(AbueloY, Y), 
    hermanx(AbueloX, AbueloY),
    X \= Y,
    \+ primx(X, Y).  % No son primos de primer grado
primo_segundo(X, Y) :- primx_segundo(X, Y), hombre(X).
prima_segunda(X, Y) :- primx_segundo(X, Y), mujer(X).

% Tix (tío o tía)
tix(X, Y) :- 
    pom(Padre, Y), 
    hermanx(X, Padre).
tio(X, Y) :- tix(X, Y), hombre(X).
tia(X, Y) :- tix(X, Y), mujer(X).

% TixPolitico (tío/a político)
tix_politico(X, Y) :- 
    tix(Tio, Y), 
    casado(X, Tio),
    X \= Tio.
tio_politico(X, Y) :- tix_politico(X, Y), hombre(X).
tia_politica(X, Y) :- tix_politico(X, Y), mujer(X).

% Sobrinx (sobrino o sobrina)
sobrinx(X, Y) :- 
    pom(Hermano, X), 
    hermanx(Hermano, Y).
sobrino(X, Y) :- sobrinx(X, Y), hombre(X).
sobrina(X, Y) :- sobrinx(X, Y), mujer(X).

% Cuñadx
cuñadx(X, Y) :- 
    casado(Y, Conyuge), 
    hermanx(X, Conyuge),
    pom(X, _).  % X tiene al menos un hijo
cuñado(X, Y) :- cuñadx(X, Y), hombre(X).
cuñada(X, Y) :- cuñadx(X, Y), mujer(X).

% Suegrx 
suegrx(X, Y) :- 
    casado(Y, Conyuge), 
    pom(X, Conyuge).
suegro(X, Y) :- suegrx(X, Y), hombre(X).
suegra(X, Y) :- suegrx(X, Y), mujer(X).
