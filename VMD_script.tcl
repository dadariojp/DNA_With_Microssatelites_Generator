#!/usr/bin/env tclsh
# Script VMD para converter arquivos .xyz para formato LAMMPS data

# Defina o caminho para a pasta contendo os arquivos .xyz
set diretorio "C:/Users/Joao Dadario/Desktop/IC/DNA's"

# Lista de valores de X
set valores_X {2 4 6 8 10}

# Processa cada arquivo
foreach X $valores_X {
    # Constrói o nome do arquivo .xyz
    set arquivo_xyz "$diretorio/2CAG${X}.xyz"
    
    # Constrói o nome do arquivo de saída .data
    set arquivo_data "$diretorio/3CAG${X}.data"
    
    # Verifica se o arquivo .xyz existe
    if {[file exists $arquivo_xyz]} {
        puts "Processando: $arquivo_xyz"
        
        # Carrega a molécula
        mol new $arquivo_xyz
        
        # Define a caixa de simulação
        pbc set {80 80 2600 90 90 90}
        
        # Salva no formato LAMMPS data
        topo writelammpsdata $arquivo_data charge
        
        # Remove a molécula da memória para liberar recursos
        mol delete all
        
        puts "Arquivo salvo: $arquivo_data"
    } else {
        puts "Arquivo não encontrado: $arquivo_xyz"
    }
}

puts "Processamento concluído!"
