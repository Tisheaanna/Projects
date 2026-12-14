//show: entrer length
Console.WriteLine("Please, enter the length in cm :");

//read length
string saisielength = Console.ReadLine() ?? "N/A"; //Je créer une variable chaine de caractere affecter realine si nul, afficher "".

//convert into integrer (int)
int length = int.Parse(saisielength);


//show: entrer width
Console.WriteLine("Please, enter the width in cm : ");

//read width (string)
string saisiewidth = Console.ReadLine() ?? "N/A";

// convert into integrer (int) ou entier en français (int.parce)
int width = int.Parse(saisiewidth);

//surface calcul 
int result = length * width;

//print the result 
Console.WriteLine($"The surface is {result}cm².");
