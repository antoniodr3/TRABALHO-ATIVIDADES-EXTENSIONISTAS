


from flask import Flask, render_template, redirect, url_for, flash
from forms import CadastroForm, LoginForm

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui'  # Necessário para usar Flask-WTF

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    form = CadastroForm()
    if form.validate_on_submit():
        flash(f'Cadastro realizado com sucesso para {form.nome.data}!', 'success')
        return redirect(url_for('login'))
    return render_template('cadastro.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        flash('Login realizado com sucesso!', 'success')
        return redirect(url_for('index'))
    return render_template('login.html', form=form)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)