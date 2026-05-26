// ============================================================
// static/js/main.js — JavaScript principal da aplicação
// ============================================================
// Aqui ficam funções usadas em toda a aplicação:
// - Fechar alertas
// - Confirmações de exclusão
// - Busca dinâmica com Fetch API
// - Comportamentos gerais de UI
// ============================================================


// ---- Aguarda o DOM estar completamente carregado ---- //
document.addEventListener('DOMContentLoaded', function () {

  // 1. Fecha alertas ao clicar no X
  iniciarAlertas();

  // 2. Confirma ações destrutivas (excluir, desativar)
  iniciarConfirmacoes();

  // 3. Marca link ativo na sidebar
  marcarLinkAtivo();

});


// ============================================================
// FUNÇÃO: Fechar alertas
// ============================================================

function iniciarAlertas() {
  const botoesFecha = document.querySelectorAll('.fechar-alerta');

  botoesFecha.forEach(function (botao) {
    botao.addEventListener('click', function () {
      // Pega o elemento pai (o alerta)
      const alerta = botao.closest('.alerta');

      // Animação de saída antes de remover do DOM
      alerta.style.transition = 'opacity 0.3s, transform 0.3s';
      alerta.style.opacity = '0';
      alerta.style.transform = 'translateX(10px)';

      setTimeout(function () {
        alerta.remove();
      }, 300);
    });
  });

  // Fecha automaticamente após 5 segundos
  const alertas = document.querySelectorAll('.alerta');
  alertas.forEach(function (alerta) {
    setTimeout(function () {
      if (alerta && alerta.parentNode) {
        alerta.style.transition = 'opacity 0.5s';
        alerta.style.opacity = '0';
        setTimeout(function () { alerta.remove(); }, 500);
      }
    }, 5000);
  });
}


// ============================================================
// FUNÇÃO: Confirmações antes de ações destrutivas
// ============================================================

function iniciarConfirmacoes() {
  // Formulários com data-confirmar="Mensagem de confirmação"
  const formularios = document.querySelectorAll('form[data-confirmar]');

  formularios.forEach(function (form) {
    form.addEventListener('submit', function (event) {
      const mensagem = form.getAttribute('data-confirmar');
      const confirmado = confirm(mensagem);

      if (!confirmado) {
        event.preventDefault(); // Cancela o envio
      }
    });
  });
}


// ============================================================
// FUNÇÃO: Marcar link ativo na sidebar
// ============================================================

function marcarLinkAtivo() {
  const links = document.querySelectorAll('.sidebar-nav a');
  const caminhoAtual = window.location.pathname;

  links.forEach(function (link) {
    // Verifica se o href do link está no caminho atual
    if (link.getAttribute('href') === caminhoAtual) {
      link.classList.add('ativo');
    } else if (caminhoAtual.startsWith(link.getAttribute('href')) &&
               link.getAttribute('href') !== '/') {
      link.classList.add('ativo');
    }
  });
}


// ============================================================
// FUNÇÃO: Busca dinâmica de livros (Fetch API)
// Usada na página de novo empréstimo
// ============================================================

function buscarLivros(termoBusca, callbackResultado) {
  // Se a busca estiver vazia, não faz nada
  if (!termoBusca || termoBusca.length < 2) {
    callbackResultado([]);
    return;
  }

  // Faz requisição GET para a API Flask
  fetch('/livros/api/buscar?q=' + encodeURIComponent(termoBusca))
    .then(function (resposta) {
      // Converte a resposta de JSON para objeto JavaScript
      return resposta.json();
    })
    .then(function (dados) {
      // Chama a função de callback com os dados recebidos
      callbackResultado(dados);
    })
    .catch(function (erro) {
      console.error('Erro na busca:', erro);
      callbackResultado([]);
    });
}


// ============================================================
// FUNÇÃO: Formatar data para exibição (DD/MM/AAAA)
// ============================================================

function formatarData(dataString) {
  if (!dataString) return '—';
  const data = new Date(dataString);
  return data.toLocaleDateString('pt-BR');
}


// ============================================================
// FUNÇÃO: Validação de formulários antes do envio
// ============================================================

function validarFormulario(idFormulario) {
  const form = document.getElementById(idFormulario);
  if (!form) return true;

  const camposObrigatorios = form.querySelectorAll('[required]');
  let valido = true;

  camposObrigatorios.forEach(function (campo) {
    if (!campo.value.trim()) {
      campo.style.borderColor = '#c0392b';
      valido = false;
    } else {
      campo.style.borderColor = '';
    }
  });

  if (!valido) {
    alert('Por favor, preencha todos os campos obrigatórios.');
  }

  return valido;
}
