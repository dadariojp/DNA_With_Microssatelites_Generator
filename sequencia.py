import random

# =========================
# CONFIGURAÇÃO
# =========================
C = 176
A = 189
G = 182
T = 153
NUM_BLOCOS = 3
COMPRIMENTO_TOTAL = C + A + G + T

# Nome do arquivo de saída
NOME_ARQUIVO = "sequencias_microssatelites.txt"

# =========================
# 1. Cria a sequência inicial sem "CAG"
# =========================

def criar_sequencia_inicial():
    """Cria uma sequência inicial aleatória sem trincas CAG"""
    restantes = ["C"]*C + ["A"]*A + ["G"]*G + ["T"]*T
    sequencia = []
    
    while restantes:
        random.shuffle(restantes)
        for i, base in enumerate(restantes):
            if len(sequencia) >= 2 and sequencia[-2] == "C" and sequencia[-1] == "A" and base == "G":
                continue
            sequencia.append(base)
            restantes.pop(i)
            break
    
    return "".join(sequencia)

# =========================
# 2. Função para inserir blocos de tamanho variável
# =========================

def inserir_blocos_fixos(sequencia_final, tamanho_bloco):
    """Insere blocos CAG de tamanho especificado em posições fixas"""
    comprimento_bloco = 3 * tamanho_bloco
    
    # Define posições fixas: início, meio e fim
    pos_inicio = 0
    pos_meio = (COMPRIMENTO_TOTAL - comprimento_bloco) // 2
    pos_fim = COMPRIMENTO_TOTAL - comprimento_bloco
    
    # Verifica se os blocos cabem sem sobreposição
    if pos_meio < pos_inicio + comprimento_bloco or pos_fim < pos_meio + comprimento_bloco:
        return None, "Blocos se sobrepõem", []
    
    POSICOES_FIXAS = [pos_inicio, pos_meio, pos_fim]
    
    Sequencia = list(sequencia_final)
    used_positions = set()
    
    # Marca as posições que serão ocupadas
    for pos in POSICOES_FIXAS:
        used_positions.update(range(pos, pos + comprimento_bloco))
    
    # Para cada bloco, ajusta as bases para que seja "CAG" repetido
    for pos in POSICOES_FIXAS:
        desejadas = []
        for _ in range(tamanho_bloco):
            desejadas.extend(['C', 'A', 'G'])
        
        for i in range(comprimento_bloco):
            if Sequencia[pos + i] != desejadas[i]:
                # Coletar todas as posições externas com a base desejada
                pos_externas = [j for j in range(len(Sequencia)) 
                              if j not in used_positions and Sequencia[j] == desejadas[i]]
                
                if pos_externas:
                    j = random.choice(pos_externas)
                    Sequencia[pos + i], Sequencia[j] = Sequencia[j], Sequencia[pos + i]
                else:
                    # Busca alternativa: tenta encontrar em toda a sequência
                    for j in range(len(Sequencia)):
                        if j not in used_positions and Sequencia[j] == desejadas[i]:
                            Sequencia[pos + i], Sequencia[j] = Sequencia[j], Sequencia[pos + i]
                            break
                    else:
                        return None, f"Base {desejadas[i]} insuficiente fora dos blocos", POSICOES_FIXAS
    
    return "".join(Sequencia), "Sucesso", POSICOES_FIXAS

# =========================
# 3. Função para verificar sequência
# =========================

def verificar_sequencia(sequencia, tamanho_bloco):
    """Verifica se a sequência atende aos critérios"""
    num_C = sequencia.count("C")
    num_A = sequencia.count("A")
    num_G = sequencia.count("G")
    num_T = sequencia.count("T")
    
    # Verifica contagem
    if num_C != C or num_A != A or num_G != G or num_T != T:
        return False, f"Contagem incorreta: C={num_C}({C}), A={num_A}({A}), G={num_G}({G}), T={num_T}({T})"
    
    # Verifica blocos
    comprimento_bloco = 3 * tamanho_bloco
    pos_inicio = 0
    pos_meio = (COMPRIMENTO_TOTAL - comprimento_bloco) // 2
    pos_fim = COMPRIMENTO_TOTAL - comprimento_bloco
    
    blocos_esperados = ["CAG" * tamanho_bloco] * 3
    blocos_reais = [
        sequencia[pos_inicio:pos_inicio + comprimento_bloco],
        sequencia[pos_meio:pos_meio + comprimento_bloco],
        sequencia[pos_fim:pos_fim + comprimento_bloco]
    ]
    
    for i, (esperado, real) in enumerate(zip(blocos_esperados, blocos_reais)):
        if esperado != real:
            return False, f"Bloco {i+1} incorreto"
    
    return True, "Tudo correto"

# =========================
# 4. Função para calcular porcentagem de microssatélites
# =========================

def calcular_percentual_microssatelites(tamanho_bloco):
    """Calcula a porcentagem da sequência ocupada por microssatélites"""
    comprimento_bloco = 3 * tamanho_bloco
    total_bases_micros = comprimento_bloco * NUM_BLOCOS
    percentual = (total_bases_micros / COMPRIMENTO_TOTAL) * 100
    return percentual

# =========================
# 5. GERAÇÃO E SALVAMENTO DAS SEQUÊNCIAS
# =========================

def main():
    """Função principal que gera e salva todas as sequências"""
    
    print("=" * 70)
    print("GERADOR DE SEQUÊNCIAS COM BLOCO CAG DE TAMANHO VARIÁVEL")
    print("=" * 70)
    
    # Calcula limite máximo baseado nas bases disponíveis
    max_n_C = C // 3
    max_n_A = A // 3
    max_n_G = G // 3
    MAX_TAMANHO = min(max_n_C, max_n_A, max_n_G)
    
    print(f"\nConfiguração inicial:")
    print(f"- Bases disponíveis: C={C}, A={A}, G={G}, T={T}")
    print(f"- Tamanho máximo teórico por bloco: {MAX_TAMANHO} repetições")
    print(f"- Número de blocos: {NUM_BLOCOS}")
    print(f"- Posições: início, meio e fim da sequência")
    print(f"\nArquivo de saída: {NOME_ARQUIVO}")
    
    # Cria sequência inicial
    print("\nCriando sequência base inicial...")
    sequencia_base = criar_sequencia_inicial()
    print("✓ Sequência base criada com sucesso!")
    
    # Abre arquivo para escrita
    with open(NOME_ARQUIVO, 'w', encoding='utf-8') as arquivo:
        # Escreve cabeçalho do arquivo
        arquivo.write(f"ARQUIVO DE SEQUÊNCIAS COM MICROSSATÉLITES CAG\n")
        arquivo.write(f"Configuração: C={C}, A={A}, G={G}, T={T}, {NUM_BLOCOS} blocos\n")
        arquivo.write(f"Total de bases: {COMPRIMENTO_TOTAL}\n")
        arquivo.write(f"Formato: CAGX (tamanho) - X% microssatélites\n")
        arquivo.write("=" * 80 + "\n\n")
        
        # Contador de sequências geradas com sucesso
        sequencias_geradas = 0
        sequencias_falhas = 0
        
        # Itera sobre os tamanhos de bloco
        for tamanho_bloco in range(1, MAX_TAMANHO + 1):
            print(f"\nProcessando tamanho de bloco: {tamanho_bloco}/{MAX_TAMANHO}...")
            
            # Insere blocos na sequência
            sequencia_modificada, status, posicoes = inserir_blocos_fixos(sequencia_base, tamanho_bloco)
            
            if sequencia_modificada is None:
                print(f"  ✗ Tamanho {tamanho_bloco}: {status}")
                sequencias_falhas += 1
                continue
            
            # Verifica a sequência
            sucesso, mensagem = verificar_sequencia(sequencia_modificada, tamanho_bloco)
            
            if sucesso:
                # Calcula porcentagem de microssatélites
                percentual = calcular_percentual_microssatelites(tamanho_bloco)
                
                # Escreve cabeçalho simplificado
                arquivo.write(f"CAG{tamanho_bloco} - {percentual:.2f}%\n")
                arquivo.write(f"{sequencia_modificada}\n\n")
                
                sequencias_geradas += 1
                print(f"  ✓ Tamanho {tamanho_bloco}: sequência gerada e salva com sucesso")
                
                # Verificação adicional impressa no console
                num_C = sequencia_modificada.count("C")
                num_A = sequencia_modificada.count("A")
                num_G = sequencia_modificada.count("G")
                num_T = sequencia_modificada.count("T")
                print(f"    Verificação: C={num_C}({C}), A={num_A}({A}), G={num_G}({G}), T={num_T}({T})")
                print(f"    Microssatélites: {percentual:.2f}% da sequência")
            else:
                print(f"  ✗ Tamanho {tamanho_bloco}: {mensagem}")
                sequencias_falhas += 1
        
        # Escreve rodapé do arquivo
        arquivo.write("=" * 80 + "\n")
        arquivo.write(f"RESUMO FINAL\n")
        arquivo.write("=" * 80 + "\n")
        arquivo.write(f"Total de sequências geradas com sucesso: {sequencias_geradas}\n")
        arquivo.write(f"Total de falhas: {sequencias_falhas}\n")
        arquivo.write(f"Tamanho máximo testado: {MAX_TAMANHO}\n")
        arquivo.write(f"Tamanho da sequência: {COMPRIMENTO_TOTAL} bases\n")
        
        # Adiciona estatísticas finais
        if sequencias_geradas > 0:
            maior_percentual = calcular_percentual_microssatelites(sequencias_geradas)
            arquivo.write(f"Maior percentual de microssatélites: {maior_percentual:.2f}%\n")
    
    # Relatório final
    print(f"\n{'='*70}")
    print("PROCESSO CONCLUÍDO!")
    print(f"{'='*70}")
    print(f"Sequências salvas no arquivo: {NOME_ARQUIVO}")
    print(f"Total de tamanhos testados: {MAX_TAMANHO}")
    print(f"Sequências geradas com sucesso: {sequencias_geradas}")
    print(f"Sequências com falha: {sequencias_falhas}")
    print(f"Taxa de sucesso: {(sequencias_geradas/MAX_TAMANHO)*100:.1f}%")
    
    if sequencias_geradas > 0:
        maior_percentual = calcular_percentual_microssatelites(sequencias_geradas)
        print(f"\nESTATÍSTICAS FINAIS:")
        print(f"- Tamanhos de bloco gerados: 1 a {sequencias_geradas}")
        print(f"- Maior bloco gerado: {sequencias_geradas} repetições de CAG")
        print(f"- Maior percentual de microssatélites: {maior_percentual:.2f}%")
        print(f"- Total de bases em sequência: {COMPRIMENTO_TOTAL}")
    
    print(f"\nFORMATO DO ARQUIVO:")
    print(f"CAG1 - X.XX%")
    print(f"sequência...")
    print(f"\nCAG2 - Y.YY%")
    print(f"sequência...")

# =========================
# 6. Execução principal
# =========================

if __name__ == "__main__":
    main()