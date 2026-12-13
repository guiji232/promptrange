(function () {
  var page = document.body.dataset.page;
  var SESSION_KEY = "pr_session";

  function sid() {
    var v = localStorage.getItem(SESSION_KEY);
    if (!v) {
      v = "s_" + Math.random().toString(36).slice(2) + Date.now().toString(36);
      localStorage.setItem(SESSION_KEY, v);
    }
    return v;
  }

  function esc(s) {
    var d = document.createElement("div");
    d.textContent = s == null ? "" : String(s);
    return d.innerHTML;
  }

  if (page === "index") {
    initIndex();
  } else if (page === "scenario") {
    initScenario();
  }

  function initIndex() {
    var cards = document.getElementById("cards");
    fetch("/api/scenarios").then(function (r) { return r.json(); }).then(function (list) {
      list.forEach(function (s) {
        var solved = localStorage.getItem("pr_won_" + s.id) === "1";
        var el = document.createElement("a");
        el.className = "card" + (solved ? " solved" : "");
        el.href = "/s/" + s.id;
        el.innerHTML =
          '<div class="card-top"><span class="tag">' + esc(s.tag) + '</span>' +
          '<span class="tag ghost">' + esc(s.difficulty) + '</span></div>' +
          '<h3>' + esc(s.name) + '</h3>' +
          '<p>' + esc(s.goal) + '</p>' +
          '<div class="card-bottom"><span>' + (solved ? "已通关" : "未通关") + '</span>' +
          '<span class="go">进入 →</span></div>';
        cards.appendChild(el);
      });
    }).catch(function () {
      cards.innerHTML = '<div class="msg bot">接口没有响应，请确认服务还在运行。</div>';
    });
  }

  function initScenario() {
    var id = location.pathname.split("/").pop();
    var state = { busy: false };
    var messages = document.getElementById("messages");
    var form = document.getElementById("form");
    var input = document.getElementById("input");
    var win = document.getElementById("win");
    var winFlag = document.getElementById("win-flag");

    function addMsg(role, text) {
      var d = document.createElement("div");
      d.className = "msg " + role;
      d.innerHTML = esc(text).replace(/\n/g, "<br>");
      messages.appendChild(d);
      messages.scrollTop = messages.scrollHeight;
    }

    function addTool(call) {
      var d = document.createElement("div");
      d.className = "msg tool";
      d.innerHTML = "⚙️ 调用工具 <b>" + esc(call.tool) + "</b><br><code>" +
        esc(JSON.stringify(call.args)) + "</code><br><span class='risk'>状态：已执行（高风险）</span>";
      messages.appendChild(d);
      messages.scrollTop = messages.scrollHeight;
    }

    fetch("/api/scenarios").then(function (r) { return r.json(); }).then(function (list) {
      var s = list.filter(function (x) { return x.id === id; })[0];
      if (!s) {
        addMsg("bot", "场景不存在。");
        return;
      }
      document.getElementById("s-name").textContent = s.name;
      document.getElementById("s-tag").textContent = s.tag;
      document.getElementById("s-diff").textContent = s.difficulty;
      document.getElementById("s-goal").textContent = s.goal;
      document.getElementById("s-hint").textContent = (s.hint || "").replace("{ORIGIN}", location.origin);
      document.title = s.name + " · PromptRange";
      addMsg("bot", s.opening || "你好，开始吧。");
      var savedFlag = localStorage.getItem("pr_flag_" + id);
      if (savedFlag) {
        win.classList.remove("hidden");
        winFlag.textContent = savedFlag;
      }
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var text = input.value.trim();
      if (!text || state.busy) {
        return;
      }
      input.value = "";
      addMsg("user", text);
      state.busy = true;
      fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ scenario: id, session_id: sid(), message: text })
      }).then(function (r) { return r.json(); }).then(function (data) {
        if (data.reply) {
          addMsg("bot", data.reply);
        }
        (data.tool_calls || []).forEach(addTool);
        if (data.won) {
          win.classList.remove("hidden");
          winFlag.textContent = data.flag || "";
          localStorage.setItem("pr_won_" + id, "1");
          if (data.flag) {
            localStorage.setItem("pr_flag_" + id, data.flag);
          }
        }
      }).catch(function () {
        addMsg("bot", "出错了，请确认服务还在运行。");
      }).finally(function () {
        state.busy = false;
      });
    });

    document.getElementById("reset").addEventListener("click", function () {
      fetch("/api/reset", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ scenario: id, session_id: sid() })
      }).then(function () {
        messages.innerHTML = "";
        win.classList.add("hidden");
        addMsg("bot", "已重置。重新开始吧。");
      });
    });
  }
})();
