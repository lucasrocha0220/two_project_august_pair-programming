Aqui está a documentação completa do seu código Python/Tkinter, organizada de forma clara e estruturada para servir como manual técnico e guia de manutenção.

---

# 📖 Documentação do Sistema Gourmet Service

O **Gourmet Service** é uma aplicação desktop desenvolvida em Python com a biblioteca **Tkinter**, destinada ao gerenciamento de pedidos e visualização de cardápios interativos. O sistema conta com suporte a temas (claro e escuro), persistência de dados em arquivos JSON e validação simples de acesso.

---

## 🛠️ Tecnologias e Bibliotecas Utilizadas

* **Python 3.x**: Linguagem base do projeto.
* **`tkinter` / `tkinter.ttk**`: Interface gráfica (GUI) e widgets estilizados (como `Notebook` e `Combobox`).
* **`tkinter.messagebox`**: Exibição de alertas e mensagens de confirmação ao usuário.
* **`json`**: Leitura e escrita de dados locais (`cardapio.json` e `pedidos.json`).
* **`os`**: Verificação da existência de arquivos no sistema de arquivos.
* **`datetime`**: Gerenciamento de marcas temporais e IDs para emissão de pedidos.

---

## 📂 Arquivos e Persistência de Dados

### 1. `cardapio.json`

Armazena a estrutura de produtos organizados por categorias. Se o arquivo não existir na inicialização, o sistema cria o arquivo automaticamente utilizando os dados padrões definidos na constante `CARDAPIO_PADRAO`.

**Estrutura do JSON:**

```json
{
  "cardapio": [
    {
      "categoria": "NOME_DA_CATEGORIA",
      "itens": [
        {
          "id": 101,
          "nome": "Nome do Item",
          "preco": 0.00,
          "descricao": "Descrição detalhada do item."
        }
      ]
    }
  ]
}

```

### 2. `pedidos.json`

Registra o histórico de todos os pedidos finalizados na aplicação em formato de lista JSON.

**Estrutura de cada Pedido Gravado:**

```json
{
  "id_pedido": 1700000000,
  "data_hora": "YYYY-MM-DD HH:MM:SS",
  "cliente": {
    "nome": "Nome do Cliente",
    "usuario": "usuario123",
    "forma_pagamento": "PIX"
  },
  "itens": [
    {
      "item": "Nome do Item",
      "quantidade": 1,
      "preco_unitario": 0.00,
      "subtotal": 0.00
    }
  ],
  "total": 0.00
}

```

---

## ⚙️ Funções Globais

### `carregar_cardapio_json()`

* **Objetivo**: Carregar o menu a partir do arquivo `cardapio.json`.
* **Funcionamento**:
1. Verifica se `cardapio.json` existe com `os.path.exists()`.
2. Se não existir, gera o arquivo com a constante `CARDAPIO_PADRAO` e o retorna.
3. Se existir, lê o arquivo codificado em UTF-8. Em caso de erro na leitura, utiliza `CARDAPIO_PADRAO` como *fallback*.



### `registrar_pedido_json(novo_pedido)`

* **Objetivo**: Salvar um novo pedido finalizado no arquivo `pedidos.json`.
* **Funcionamento**:
1. Abre e lê o histórico existente em `pedidos.json` (se disponível).
2. Adiciona o dicionário `novo_pedido` ao final da lista.
3. Reescreve o arquivo `pedidos.json` atualizado.



---

## 🎨 Classe Principal: `SistemaGourmetApp`

Gerencia o ciclo de vida da interface gráfica e a lógica da aplicação.

### Atributos Principais

| Atributo | Tipo | Descrição |
| --- | --- | --- |
| `root` | `tk.Tk` | Janela principal da aplicação Tkinter. |
| `modo_escuro` | `bool` | Flag que controla se o tema atual é escuro (`True`) ou claro (`False`). |
| `cores` | `dict` | Dicionário contendo a paleta de cores correspondente ao tema ativo (`TEMA_ESCURO` ou `TEMA_CLARO`). |
| `menu_data` | `list` | Estrutura de dados contendo as categorias e itens do cardápio carregados. |
| `dados_cliente` | `dict` | Guarda temporariamente as informações digitadas na tela de login. |
| `pedidos` | `dict` | Mapeia o nome do item para uma tupla `(spinbox_widget, preco)`. |
| `tela_atual` | `str` | Identificador da tela ativa (`"cadastro"` ou `"cardapio"`). |

---

### Métodos e Funcionalidades

#### 🖼️ Gerenciamento de Interface e Temas

* **`alternar_tema()`**: Inverte a flag `modo_escuro`, atualiza o dicionário `cores`, salva temporariamente os campos de texto preenchidos e redesenha a tela atual.
* **`criar_botao_tema(parent)`**: Cria o botão padronizado de alternância de tema no elemento pai (`parent`).

---

#### 👤 Tela 1: Cadastro / Login do Cliente

* **`mostrar_tela_cadastro()`**:
* Limpa os widgets anteriores do container principal.
* Renderiza o formulário centralizado com campos para **Nome Completo**, **Nome de Usuário**, **Senha** e **Forma de Pagamento** (`ttk.Combobox`).


* **`validar_e_entrar()`**:
* Valida se os campos obrigatórios (*Nome*, *Usuário* e *Senha*) foram preenchidos.
* Se válido, grava as informações em `self.dados_cliente` e avança para a tela do cardápio através de `mostrar_tela_cardapio()`.



---

#### 🍔 Tela 2: Cardápio Interativo

* **`mostrar_tela_cardapio()`**:
* Renderiza o cabeçalho com os dados do cliente e o botão de tema.
* Cria um painel de abas (`ttk.Notebook`) estilizado e chama `construir_abas()`.
* Adiciona o rodapé com a exibição dinâmica do **Total** e botões de ação (*Voltar* e *Finalizar*).


* **`construir_abas()`**:
* Itera pelas categorias do cardápio e cria uma aba para cada uma.
* Adiciona um `Canvas` com `Scrollbar` para permitir rolagem vertical dos itens.
* Organiza os produtos em uma grade (*grid*) configurável via constante `QUANTIDADE_COLUNAS`.
* Para cada item, cria um card com nome, preço, descrição e um `Spinbox` para escolha da quantidade.


* **`atualizar_total()`**:
* Percorre o dicionário `self.pedidos`, lê os valores selecionados nos `Spinbox` e recalcula o valor total em tempo real, atualizando o rótulo `lbl_total`.


* **`finalizar_pedido()`**:
* Coleta os itens que possuem quantidade maior que zero.
* Caso nenhum item tenha sido selecionado, exibe um alerta `messagebox.showwarning`.
* Monta a estrutura JSON com a data/hora atual (`datetime.now()`) e os dados do pedido.
* Chama `registrar_pedido_json()` para salvar no disco.
* Exibe a comanda em um `messagebox.showinfo`, reseta o formulário e retorna à tela inicial.



---

## 🚀 Como Executar a Aplicação

1. Certifique-se de ter o Python 3 instalado no sistema.
2. Salve o código em um arquivo denominado `main.py` (ou outro nome de sua preferência).
3. Execute o comando no terminal:

```bash
python main.py

```