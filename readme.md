# 👽 Alien Escape

**Alien Escape** é um jogo de plataforma 2D desenvolvido em Python utilizando o framework **Pygame Zero (pgzero)**. O objetivo é guiar o pequeno alienígena através de obstáculos e inimigos perigosos até alcançar a placa de saída.

Este projeto foi desenvolvido como parte de um teste técnico, focando em código limpo, lógica de programação e conformidade estrita com os requisitos (sem uso direto da biblioteca Pygame para lógica de jogo).

---

## 📋 Funcionalidades

* **Mecânica de Plataforma:** Física de gravidade, pulo e colisão com plataformas.
* **Sistema de Animação:** Sprites animados para o herói (parado, andando, pulando) e inimigos.
* **Inimigos com IA:**
    * *Slime:* Patrulha rápida cobrindo grandes áreas.
    * *Barnacle (Roxo):* Sentinela lento que vigia plataformas específicas.
* **Menu Interativo:**
    * Botão **Start**: Inicia o jogo.
    * Botão **Sound**: Liga/Desliga globalmente a música e efeitos sonoros.
    * Botão **Quit**: Encerra a aplicação.
* **Áudio:** Música de fundo em loop e efeitos sonoros para pulo, dano e vitória.
* **Estados de Jogo:** Menu Principal, Gameplay, Game Over e Vitória.

---

## 🛠️ Requisitos

Para executar este jogo, você precisa ter instalado:

* **Python 3.x**
* **Pygame Zero**

---

## 🚀 Instalação e Execução

Siga os passos abaixo para rodar o jogo em sua máquina:

1.  **Clone ou baixe o projeto:**
    Extraia o arquivo `.zip` em uma pasta de sua preferência.

2.  **Crie um Ambiente Virtual (Recomendado):**
    ```bash
    python -m venv .venv
    # Windows:
    .\.venv\Scripts\activate
    # Linux/Mac:
    source .venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```
    *(Ou manualmente: `pip install pgzero`)*

4.  **Execute o jogo:**
    ```bash
    pgzrun game.py
    ```

---

## 🎮 Controles

| Tecla / Ação | Função |
| :--- | :--- |
| **Seta Esquerda** | Mover para a esquerda |
| **Seta Direita** | Mover para a direita |
| **Espaço** | Pular |
| **Mouse (Clique)** | Interagir com botões do Menu |
| **Tecla R** | Reiniciar o jogo (após Vitória ou Game Over) |

---

## 📂 Estrutura do Projeto

```text
Alien_Escape/
│
├── images/          # Sprites do herói, inimigos e cenário
├── sounds/          # Efeitos sonoros (pulo, dano, vitória)
├── music/           # Música de fundo (theme.ogg)
├── game.py          # Código fonte principal
├── requirements.txt # Lista de dependências
└── README.md        # Documentação do projeto
```

## 📝 Observações Técnicas

* **Restrições:** O código respeita a regra de **não utilizar a biblioteca `pygame` diretamente** para transformações ou lógica. A classe `Rect` foi importada conforme permitido nas exceções.
* **Assets:** As imagens foram pré-processadas para garantir a escala correta sem necessidade de redimensionamento em tempo de execução (runtime).
* **Código:** As variáveis e classes seguem o padrão PEP8 e nomenclatura em inglês.

---

## 🎨 Créditos

* **Desenvolvimento:** João Paulo Melo Amorim
* **Assets Gráficos:** Kenney Assets (Pixel Platformer)
* **Audio:** Kenney Assets (Audio Pack)