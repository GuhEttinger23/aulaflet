# import flet as ft

# def main(page: ft.Page):
#     page.title = "Minha primeiro aplicacaçao flet"
#     page.dark_theme = ft.Theme(color_scheme_seed=ft.Colors.WHITE)
#     page.add(

#         ft.Text('Bem-vindo a minha aplicaçao flet'),
#         ft.ElevatedButton("Aperte", bgcolor= "#1A5D9B")

#     )

#     ft.Column(
#        controls=[
#         ft.ElevatedButton("Aperte", bgcolor= "#1A5D9B"),
#         ft.Text('Bem-vindo a minha aplicaçao flet')
        

#        ]

#     )
#     page.add
# ft.app(target=main)    



# import flet as ft

# def main(page: ft.Page):
    
    # page.title = "Formulário de Cadastro"
    # page.vertical_alignment = "center"
    # page.horizontal_alignment = "center"

    # # Campos de entrada
    # nome = ft.TextField(label="Nome", width=300)
    # sobrenome = ft.TextField(label="Sobrenome", width=300)
    # email = ft.TextField(label="E-mail", width=300)
    # senha = ft.TextField(label="Senha", password=True, can_reveal_password=True, width=300)
    # telefone = ft.TextField(label="Telefone", width=300)

    # # Dropdown de gênero
    # genero = ft.Dropdown(
    #     label="Gênero",
    #     options=[
    #         ft.dropdown.Option("Masculino"),
    #         ft.dropdown.Option("Feminino"),
    #         ft.dropdown.Option("Outro"),
    #     ],
    #     width=300
    # )

    # # Checkbox de aceite de termos
    # termos = ft.Checkbox(label="Aceito os termos e condições")

    # # Texto de feedback
    # resultado = ft.Text("")

#     # Função do botão
#     def cadastrar(e):
#         if not termos.value:
#             resultado.value = "⚠️ Você precisa aceitar os termos."
#         else:
#             resultado.value = f"✅ Cadastro realizado com sucesso!\nBem-vindo(a), {nome.value} {sobrenome.value}."
#         page.update()

#     # Botão de envio
#     btn = ft.ElevatedButton(text="Cadastrar", on_click=cadastrar)

#     # Layout em coluna
#     form = ft.Column(
#         controls=[
#             ft.Row([nome, sobrenome], alignment="center"),
#             email,
#             senha,
#             telefone,
#             genero,
#             termos,
#             btn,
#             resultado
#         ],
#         alignment="center",
#         horizontal_alignment="center",
#         spacing=15
#     )

#     page.add(form)

# ft.app(target=main)





import flet as ft

def main(page: ft.Page):
    page.title = "Lista de Tarefas"
    page.vertical_alignment = ft.MainAxisAlignment.START

    tarefas = ft.Column()

    def adicionar_tarefa(e):
        if campo_tarefa.value.strip():
            # Função que remove a tarefa ao marcar
            def marcar_concluida(ev):
                tarefas.controls.remove(tarefa)
                page.update()

            tarefa = ft.Checkbox(label=campo_tarefa.value, on_change=marcar_concluida)
            tarefas.controls.append(tarefa)
            campo_tarefa.value = ""
            page.update()

    campo_tarefa = ft.TextField(hint_text="Digite uma tarefa...", expand=True)
    botao_adicionar = ft.ElevatedButton("Adicionar", on_click=adicionar_tarefa)

    page.add(
        ft.Row([campo_tarefa, botao_adicionar]),
        tarefas
    )

ft.app(target=main)
