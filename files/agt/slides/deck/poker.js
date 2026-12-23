/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Poker (AGT Bölüm 1). Türkçe ve İngilizce sayfa aynı dosyayı kullanır; dil .agt-poker kökünün lang değerinden okunur.
   Oyun motoru ve bilgisayar oyuncularının kuralları jsholdem (sourceforge.net/projects/jsholdem) ile tansey/js_poker
   (github.com/tansey/js_poker) projelerinden, JS/CSS Poker (15 Ocak 2024) üzerinden uyarlanmıştır. */
(function () {
"use strict";
var root = document.querySelector(".agt-poker");
if (!root) return;
var EN = root.lang === "en";
function t(tr, en) { return EN ? en : tr; }
function tl(n) { return n + " TL"; }
var countSel = document.getElementById("pk-count"), speedSel = document.getElementById("pk-speed");

/* ---------- oyun motoru ---------- */
var START_DATE;

var NUM_ROUNDS;

var RUN_EM = 0;

var STARTING_BANKROLL = 500;

var PLAYER_COUNT = 4;

var PK_TIMERS = [];

function pk_later(func, delay) {
 var args = Array.prototype.slice.call(arguments, 2);
 var id = setTimeout(function() {
  PK_TIMERS.splice(PK_TIMERS.indexOf(id), 1);
  func.apply(null, args);
 }, delay);
 PK_TIMERS.push(id);
}

function pk_stop_timers() {
 PK_TIMERS.forEach(clearTimeout);
 PK_TIMERS = [];
}

function set_player_count(count) {
 PLAYER_COUNT = Math.min(10, Math.max(2, Number(count) || 4));
 new_game();
}

var SMALL_BLIND;

var BIG_BLIND;

var global_speed = 1;

/* bilgisayar oyuncularının kuralları bu ikisine bakar */
var HUMAN_WINS_AGAIN = 0;

var HUMAN_GOES_ALL_IN = 0;

var cards = new Array(52);

var players;

var board, deck_index, button_index;

var current_bettor_index, current_bet_amount, current_min_raise;

function player(name, bankroll, carda, cardb, status, total_bet, subtotal_bet) {
 this.name = name;
 this.bankroll = bankroll;
 this.carda = carda;
 this.cardb = cardb;
 this.status = status;
 this.total_bet = total_bet;
 this.subtotal_bet = subtotal_bet;
}

function init() {
 make_deck();
 write_settings_frame();
 new_game();
}

function make_deck() {
 var i;
 var j = 0;
 for (i = 2; i < 15; i++) {
  cards[j++] = "h" + i;
  cards[j++] = "d" + i;
  cards[j++] = "c" + i;
  cards[j++] = "s" + i;
 }
}

function new_game() {
 pk_stop_timers();
 close_window();
 global_pot_remainder = 0;
 START_DATE = new Date;
 NUM_ROUNDS = 0;
 HUMAN_WINS_AGAIN = 0;
 pk_reset();
 new_game_continues(PLAYER_COUNT - 1);
}

function new_game_continues(req_no_opponents) {
 var my_players = [ new player("惠辰國", 0, "", "", "", 0, 0), new player("Jani Sointula", 0, "", "", "", 0, 0), new player("Annette Obrestad", 0, "", "", "", 0, 0), new player("Ricardo Chauriye", 0, "", "", "", 0, 0), new player("Jennifer Shahade", 0, "", "", "", 0, 0), new player("Theo Jørgensen", 0, "", "", "", 0, 0), new player("Marek Židlický", 0, "", "", "", 0, 0), new player("Brzęczyszczykiewicz", 0, "", "", "", 0, 0), new player("Chris Moneymaker", 0, "", "", "", 0, 0) ];
 players = new Array(req_no_opponents + 1);
 var player_name = getLocalStorage("playername");
 if (!player_name) {
  player_name = t("Sen", "You");
 }
 players[0] = new player(player_name, 0, "", "", "", 0, 0);
 my_players.sort(compRan);
 var i;
 for (i = 1; i < players.length; i++) {
  players[i] = my_players[i - 1];
 }
 make_seats(players.length);
 reset_player_statuses(0);
 clear_bets();
 for (i = 0; i < players.length; i++) {
  players[i].bankroll = STARTING_BANKROLL;
 }
 button_index = Math.floor(Math.random() * players.length);
 new_round();
}

function number_of_active_players() {
 var num_playing = 0;
 var i;
 for (i = 0; i < players.length; i++) {
  if (has_money(i)) {
   num_playing += 1;
  }
 }
 return num_playing;
}

function new_round() {
 RUN_EM = 0;
 NUM_ROUNDS++;
 PK_OVER = false;
 HUMAN_GOES_ALL_IN = 0;
 players.forEach(function(p) { p.act = p.note = ""; });
 reset_player_statuses(1);
 clear_bets();
 clear_pot();
 current_min_raise = 0;
 collect_cards();
 button_index = get_next_player_position(button_index, 1);
 var i;
 for (i = 0; i < players.length; i++) {
  write_player(i, 0, 0);
 }
 for (i = 0; i < board.length; i++) {
  if (i > 4) {
   continue;
  }
  board[i] = "";
  gui_lay_board_card(i, board[i]);
 }
 show_pot();
 idle_actions();
 say(t(NUM_ROUNDS + ". el", "Hand " + NUM_ROUNDS), t("Kartlar dağıtılıyor.", "Dealing the cards."));
 shuffle();
 blinds_and_deal();
}

function collect_cards() {
 board = new Array(6);
 for (var i = 0; i < players.length; i++) {
  players[i].carda = "";
  players[i].cardb = "";
 }
}

function new_shuffle() {
 function get_random_int(max) {
  return Math.floor(Math.random() * max);
 }
 var len = cards.length;
 for (var i = 0; i < len; ++i) {
  var j = i + get_random_int(len - i);
  var tmp = cards[i];
  cards[i] = cards[j];
  cards[j] = tmp;
 }
}

function shuffle() {
 new_shuffle();
 deck_index = 0;
}

function blinds_and_deal() {
 SMALL_BLIND = 5;
 BIG_BLIND = 10;
 var num_playing = number_of_active_players();
 if (num_playing == 3) {
  SMALL_BLIND = 10;
  BIG_BLIND = 20;
 } else if (num_playing < 3) {
  SMALL_BLIND = 25;
  BIG_BLIND = 50;
 }
 var small_blind = get_next_player_position(button_index, 1);
 the_bet_function(small_blind, SMALL_BLIND);
 players[small_blind].act = t("Küçük kör", "Small blind");
 write_player(small_blind, 0, 0);
 var big_blind = get_next_player_position(small_blind, 1);
 the_bet_function(big_blind, BIG_BLIND);
 players[big_blind].act = t("Büyük kör", "Big blind");
 write_player(big_blind, 0, 0);
 players[big_blind].status = "OPTION";
 current_bettor_index = get_next_player_position(big_blind, 1);
 deal_and_write_a();
}

function unroll_player(starting_player, player_pos, final_call) {
 var next_player = get_next_player_position(player_pos, 1);
 write_player(player_pos, 0, 0);
 if (starting_player == next_player) {
  pk_later(final_call, 550 * global_speed);
 } else {
  pk_later(unroll_player, 550 * global_speed, starting_player, next_player, final_call);
 }
}

function deal_and_write_a() {
 var current_player;
 var start_player;
 start_player = current_player = get_next_player_position(button_index, 1);
 do {
  players[current_player].carda = cards[deck_index++];
  current_player = get_next_player_position(current_player, 1);
 } while (current_player != start_player);
 current_player = get_next_player_position(button_index, 1);
 unroll_player(current_player, current_player, deal_and_write_b);
}

function delay_for_main() {
 pk_later(main, 1e3);
}

function deal_and_write_b() {
 var current_player = button_index;
 for (var i = 0; i < players.length; i++) {
  current_player = get_next_player_position(current_player, 1);
  if (players[current_player].cardb) {
   break;
  }
  players[current_player].cardb = cards[deck_index++];
 }
 current_player = get_next_player_position(button_index, 1);
 unroll_player(current_player, current_player, delay_for_main);
}

function go_to_betting() {
 if (get_num_betting() > 1) {
  pk_later(main, 1e3 * global_speed);
 } else {
  pk_later(ready_for_next_card, 1e3 * global_speed);
 }
}

function unroll_table(last_pos, current_pos, final_call) {
 gui_lay_board_card(current_pos, board[current_pos]);
 if (current_pos == last_pos) {
  pk_later(final_call, 150 * global_speed);
 } else {
  pk_later(unroll_table, 150 * global_speed, last_pos, current_pos + 1, final_call);
 }
}

function deal_flop() {
 deck_index++;
 say(t("Flop: üç ortak kart açılıyor", "Flop: three shared cards"), "");
 for (var i = 0; i < 3; i++) {
  board[i] = cards[deck_index++];
 }
 pk_later(unroll_table, 1e3, 2, 0, go_to_betting);
}

function deal_fourth() {
 deck_index++;
 say(t("Turn: dördüncü ortak kart", "Turn: the fourth shared card"), "");
 board[3] = cards[deck_index++];
 pk_later(unroll_table, 1e3, 3, 3, go_to_betting);
}

function deal_fifth() {
 deck_index++;
 say(t("River: son ortak kart", "River: the last shared card"), "");
 board[4] = cards[deck_index++];
 pk_later(unroll_table, 1e3, 4, 4, go_to_betting);
}

function main() {
 var increment_bettor_index = 0;
 if (players[current_bettor_index].status == "BUST" || players[current_bettor_index].status == "FOLD") {
  increment_bettor_index = 1;
 } else if (!has_money(current_bettor_index)) {
  players[current_bettor_index].status = "CALL";
  increment_bettor_index = 1;
 } else if (players[current_bettor_index].status == "CALL" && players[current_bettor_index].subtotal_bet == current_bet_amount) {
  increment_bettor_index = 1;
 } else {
  players[current_bettor_index].status = "";
  if (current_bettor_index == 0) {
   ask_human();
   return;
  } else {
   write_player(current_bettor_index, 1, 0);
   idle_actions();
   say(players[current_bettor_index].name, t("düşünüyor…", "is thinking…"));
   pk_later(bet_from_bot, 777 * global_speed, current_bettor_index);
   return;
  }
 }
 var can_break = true;
 for (var j = 0; j < players.length; j++) {
  var s = players[j].status;
  if (s == "OPTION") {
   can_break = false;
   break;
  }
  if (s != "BUST" && s != "FOLD") {
   if (has_money(j) && players[j].subtotal_bet < current_bet_amount) {
    can_break = false;
    break;
   }
  }
 }
 if (increment_bettor_index) {
  current_bettor_index = get_next_player_position(current_bettor_index, 1);
 }
 if (can_break) {
  pk_later(ready_for_next_card, 999 * global_speed);
 } else {
  pk_later(main, 999 * global_speed);
 }
}

var global_pot_remainder = 0;

function handle_end_of_round() {
 clear_turns();
 pk_hand_over();
 var candidates = new Array(players.length);
 var allocations = new Array(players.length);
 var winning_hands = new Array(players.length);
 var my_total_bets_per_player = new Array(players.length);
 var i;
 var still_active_candidates = 0;
 for (i = 0; i < candidates.length; i++) {
  allocations[i] = 0;
  my_total_bets_per_player[i] = players[i].total_bet;
  if (players[i].status != "FOLD" && players[i].status != "BUST") {
   candidates[i] = players[i];
   still_active_candidates += 1;
  }
 }
 var my_total_pot_size = get_pot_size();
 var my_best_hand_name = "";
 var best_hand_players;
 var current_pot_to_split = 0;
 var pot_remainder = 0;
 if (global_pot_remainder) {
  pot_remainder = global_pot_remainder;
  my_total_pot_size += global_pot_remainder;
  global_pot_remainder = 0;
 }
 while (my_total_pot_size > pot_remainder + .9 && still_active_candidates) {
  var winners = get_winners(candidates);
  if (!best_hand_players) {
   best_hand_players = winners;
  }
  if (!winners) {
   pot_remainder = my_total_pot_size;
   my_total_pot_size = 0;
   break;
  }
  var lowest_winner_bet = my_total_pot_size * 2;
  var num_winners = 0;
  for (i = 0; i < winners.length; i++) {
   if (!winners[i]) {
    continue;
   }
   if (!my_best_hand_name) {
    my_best_hand_name = winners[i]["hand_name"];
   }
   num_winners++;
   if (my_total_bets_per_player[i] < lowest_winner_bet) {
    lowest_winner_bet = my_total_bets_per_player[i];
   }
  }
  current_pot_to_split = pot_remainder;
  pot_remainder = 0;
  for (i = 0; i < players.length; i++) {
   if (lowest_winner_bet >= my_total_bets_per_player[i]) {
    current_pot_to_split += my_total_bets_per_player[i];
    my_total_bets_per_player[i] = 0;
   } else {
    current_pot_to_split += lowest_winner_bet;
    my_total_bets_per_player[i] -= lowest_winner_bet;
   }
  }
  var share = Math.floor(current_pot_to_split / num_winners);
  pot_remainder = current_pot_to_split - share * num_winners;
  for (i = 0; i < winners.length; i++) {
   if (my_total_bets_per_player[i] < .01) {
    candidates[i] = null;
   }
   if (!winners[i]) {
    continue;
   }
   my_total_pot_size -= share;
   allocations[i] += share;
   winning_hands[i] = winners[i].hand_name;
  }
  for (i = 0; i < candidates.length; i++) {
   if (candidates[i] == null) {
    continue;
   }
   still_active_candidates += 1;
  }
  if (still_active_candidates == 0) {
   pot_remainder = my_total_pot_size;
  }
 }
 global_pot_remainder = pot_remainder;
 pot_remainder = 0;
 var winner_text = [];
 var human_loses = 0;
 for (i = 0; i < allocations.length; i++) {
  if (allocations[i] > 0) {
   var a_string = "" + allocations[i];
   var dot_index = a_string.indexOf(".");
   if (dot_index > 0) {
    a_string = "" + a_string + "00";
    allocations[i] = a_string.substring(0, dot_index + 3) - 0;
   }
   winner_text.push(pk_esc(players[i].name) + ": <b>" + hand_bi(winning_hands[i]) + ", +" + allocations[i] + " TL</b>");
   players[i].note = hand_bi(winning_hands[i]);
   players[i].bankroll += allocations[i];
   write_player(i, 2, 1);
  } else {
   if (!has_money(i) && players[i].status != "BUST") {
    players[i].status = "BUST";
    if (i == 0) {
     human_loses = 1;
    }
   }
   if (players[i].status != "FOLD") {
    write_player(i, 0, 1);
   }
  }
 }
 HUMAN_WINS_AGAIN = allocations[0] > 5 ? HUMAN_WINS_AGAIN + 1 : 0;
 var rows = [];
 for (i = 0; i < players.length; i++) {
  if (players[i].total_bet || players[i].status != "BUST") rows.push({ name: players[i].name, put: players[i].total_bet, won: allocations[i] });
 }
 var over = number_of_active_players() < 2;
 if (over) {
  for (i = 0; i < players.length; i++) {
   if (has_money(i)) {
    players[i].bankroll += global_pot_remainder;
    global_pot_remainder = 0;
    write_player(i, 2, 1);
   }
  }
 }
 say(winner_text.length > 1 ? t("Kazananlar", "Winners") : t("Kazanan", "Winner"), winner_text.join(" · ") + (global_pot_remainder ? ". " + t("Sonraki pota " + global_pot_remainder + " TL kaldı.", global_pot_remainder + " TL carries over to the next pot.") : ""));
 var details = { label: t("Ayrıntılar", "Details"), run: function() { show_details(rows); } };
 var again = { label: t("Yeniden başlat", "Restart"), run: new_game };
 if (over || human_loses) {
  again.label = t("Yeniden oyna", "Play again");
  again.main = true;
  set_actions([ again, details ].concat(over ? [] : [ { label: t("Rakipleri izle", "Watch the others"), run: new_round } ]));
  show_end(has_money(0) ? t("Kazandın!", "You won!") : human_loses ? t("Paran bitti", "You are out of money") : t("Oyun bitti", "Game over"));
 } else if (players[0].status == "BUST") {
  set_actions([ again, details ]);
  pk_later(new_round, 1500 + 1100 * global_speed);
 } else set_actions([ { label: t("Devam", "Continue"), key: "C", main: true, run: new_round }, details, again ]);
}

function clear_turns() {
 seats.forEach(function(x) { x.el.classList.remove("is-turn"); });
}

function ready_for_next_card() {
 var num_betting = get_num_betting();
 var i;
 for (i = 0; i < players.length; i++) {
  players[i].total_bet += players[i].subtotal_bet;
 }
 clear_bets();
 players.forEach(function(p) { p.act = ""; });
 show_pot();
 if (board[4]) {
  handle_end_of_round();
  return;
 }
 current_min_raise = BIG_BLIND;
 reset_player_statuses(2);
 if (players[button_index].status == "FOLD") {
  players[get_next_player_position(button_index, -1)].status = "OPTION";
 } else {
  players[button_index].status = "OPTION";
 }
 current_bettor_index = get_next_player_position(button_index, 1);
 var show_cards = 0;
 if (num_betting < 2) {
  show_cards = 1;
 }
 if (!RUN_EM) {
  for (i = 0; i < players.length; i++) {
   if (players[i].status != "BUST" && players[i].status != "FOLD") {
    write_player(i, 0, show_cards);
   }
  }
 }
 if (num_betting < 2) {
  RUN_EM = 1;
 }
 if (!board[0]) {
  deal_flop();
 } else if (!board[3]) {
  deal_fourth();
 } else if (!board[4]) {
  deal_fifth();
 }
}

function the_bet_function(player_index, bet_amount) {
 if (players[player_index].status == "FOLD") {
  return 0;
 } else if (bet_amount >= players[player_index].bankroll) {
  bet_amount = players[player_index].bankroll;
  var old_current_bet = current_bet_amount;
  if (players[player_index].subtotal_bet + bet_amount > current_bet_amount) {
   current_bet_amount = players[player_index].subtotal_bet + bet_amount;
  }
  var new_current_min_raise = current_bet_amount - old_current_bet;
  if (new_current_min_raise > current_min_raise) {
   current_min_raise = new_current_min_raise;
  }
  players[player_index].status = "CALL";
 } else if (bet_amount + players[player_index].subtotal_bet == current_bet_amount) {
  players[player_index].status = "CALL";
 } else if (current_bet_amount > players[player_index].subtotal_bet + bet_amount) {
  return 0;
 } else if (bet_amount + players[player_index].subtotal_bet > current_bet_amount && get_pot_size() > 0 && bet_amount + players[player_index].subtotal_bet - current_bet_amount < current_min_raise) {
  if (player_index == 0) say(t("Sıra sende", "Your turn"), t("En küçük artırma şu an " + current_min_raise + " TL.", "The minimum raise is " + current_min_raise + " TL right now."));
  return 0;
 } else {
  players[player_index].status = "CALL";
  var previous_current_bet = current_bet_amount;
  current_bet_amount = players[player_index].subtotal_bet + bet_amount;
  if (get_pot_size() > 0) {
   current_min_raise = current_bet_amount - previous_current_bet;
   if (current_min_raise < BIG_BLIND) {
    current_min_raise = BIG_BLIND;
   }
  }
 }
 players[player_index].subtotal_bet += bet_amount;
 players[player_index].bankroll -= bet_amount;
 show_pot();
 return 1;
}

function human_call() {
 var to_call = current_bet_amount - players[0].subtotal_bet;
 set_actions();
 players[0].status = "CALL";
 players[0].act = to_call ? t("Gördü", "Called") : t("Pas", "Checked");
 current_bettor_index = get_next_player_position(0, 1);
 the_bet_function(0, to_call);
 write_player(0, 0, 0);
 main();
}

function handle_human_bet(bet_amount) {
 var to_call = current_bet_amount - players[0].subtotal_bet, had = current_bet_amount;
 if (!the_bet_function(0, bet_amount + to_call)) return;
 set_actions();
 players[0].status = "CALL";
 players[0].act = had ? t("Artırdı", "Raised") : t("Bahis yaptı", "Bet");
 current_bettor_index = get_next_player_position(0, 1);
 write_player(0, 0, 0);
 main();
}

function human_fold() {
 players[0].status = "FOLD";
 set_actions();
 current_bettor_index = get_next_player_position(0, 1);
 write_player(0, 0, 0);
 show_pot();
 main();
}

function bet_from_bot(x) {
 var b = 0;
 var n = current_bet_amount - players[x].subtotal_bet;
 var pk_kind = "";
 var pk_bank = players[x].bankroll;
 var pk_pot = get_pot_size();
 var pk_street = !board[0] ? 0 : (board[4] ? 3 : (board[3] ? 2 : 1));
 if (!board[0]) b = bot_get_preflop_bet(); else b = bot_get_postflop_bet();
 var pk_raw = b;
 var pk_min = current_min_raise;
 if (b >= players[x].bankroll) {
  players[x].status = "";
  pk_kind = "allin";
 } else if (b < n) {
  b = 0;
  players[x].status = "FOLD";
  pk_kind = "fold";
 } else if (b == n) {
  players[x].status = "CALL";
  pk_kind = "call";
 } else if (b > n) {
  if (b - n < current_min_raise) {
   b = n;
   players[x].status = "CALL";
   pk_kind = "small";
  } else {
   players[x].status = "";
   pk_kind = "raise";
  }
 }
 if (the_bet_function(x, b) == 0) {
  players[x].status = "FOLD";
  the_bet_function(x, 0);
  pk_kind = "fold";
 }
 players[x].act = pk_kind == "raise" ? n || pk_street == 0 ? t("Artırdı", "Raised") : t("Bahis yaptı", "Bet") : n ? t("Gördü", "Called") : t("Pas", "Checked");
 pk_record(x, pk_kind, pk_raw, b, n, pk_pot, pk_bank, pk_min, pk_street);
 write_player(current_bettor_index, 0, 0);
 current_bettor_index = get_next_player_position(current_bettor_index, 1);
 main();
}

function make_readable_rank(r) {
 if (r < 11) {
  return r;
 } else if (r == 11) {
  return "J";
 } else if (r == 12) {
  return "Q";
 } else if (r == 13) {
  return "K";
 } else if (r == 14) {
  return "A";
 }
}

function get_pot_size() {
 var p = 0;
 for (var i = 0; i < players.length; i++) {
  p += players[i].total_bet + players[i].subtotal_bet;
 }
 return p;
}

function clear_bets() {
 for (var i = 0; i < players.length; i++) {
  players[i].subtotal_bet = 0;
 }
 current_bet_amount = 0;
}

function clear_pot() {
 for (var i = 0; i < players.length; i++) {
  players[i].total_bet = 0;
 }
}

function reset_player_statuses(type) {
 for (var i = 0; i < players.length; i++) {
  if (type == 0) {
   players[i].status = "";
  } else if (type == 1 && players[i].status != "BUST") {
   players[i].status = "";
  } else if (type == 2 && players[i].status != "FOLD" && players[i].status != "BUST") {
   players[i].status = "";
  }
 }
}

function get_num_betting() {
 var n = 0;
 for (var i = 0; i < players.length; i++) {
  if (players[i].status != "FOLD" && players[i].status != "BUST" && has_money(i)) {
   n++;
  }
 }
 return n;
}

function write_settings_frame() {
 var default_speed = 2;
 var speed_i = getLocalStorage("gamespeed");
 if (speed_i == "") {
  speed_i = default_speed;
 }
 if (speed_i == null || speed_i != 0 && speed_i != 1 && speed_i != 2 && speed_i != 3 && speed_i != 4) {
  speed_i = default_speed;
 }
 set_speed(speed_i);
 document.getElementById("pk-name").addEventListener("click", change_name);
 speedSel.addEventListener("change", function() { set_speed(speedSel.value); });
 countSel.value = PLAYER_COUNT;
 countSel.addEventListener("change", function() { set_player_count(countSel.value); });
}

function index2speed(index) {
 var speeds = [ "2", "1", ".6", ".3", "0.01" ];
 return speeds[index];
}

function set_speed(index) {
 global_speed = index2speed(index);
 setLocalStorage("gamespeed", index);
 speedSel.value = index;
}

function get_next_player_position(i, delta) {
 var j = 0;
 var step = 1;
 if (delta < 0) step = -1;
 var loop_on = 0;
 do {
  i += step;
  if (i >= players.length) {
   i = 0;
  } else {
   if (i < 0) {
    i = players.length - 1;
   }
  }
  loop_on = 0;
  if (players[i].status == "BUST") loop_on = 1;
  if (players[i].status == "FOLD") loop_on = 1;
  if (++j < delta) loop_on = 1;
 } while (loop_on);
 return i;
}

function getLocalStorage(key) {
 try {
  return window.localStorage.getItem(key);
 } catch (e) {
  return null;
 }
}

function setLocalStorage(key, value) {
 try {
  window.localStorage.setItem(key, value);
 } catch (e) {}
}

function has_money(i) {
 if (players[i].bankroll >= .01) {
  return true;
 }
 return false;
}

function compRan() {
 return .5 - Math.random();
}

var HAND_TR = EN ? { "Straight Flush": "Straight flush", "Four of a Kind": "Four of a kind", "Full House": "Full house", "Flush": "Flush", "Straight": "Straight", "Three of a Kind": "Three of a kind", "Two Pair": "Two pair", "One Pair": "One pair", "High Card": "High card" }
 : { "Straight Flush": "Sıralı renk", "Four of a Kind": "Kare", "Full House": "Full house", "Flush": "Renk", "Straight": "Kent", "Three of a Kind": "Üçlü", "Two Pair": "İki çift", "One Pair": "Bir çift", "High Card": "Yüksek kart" };

function hand_bi(h) {
 return HAND_TR[h] || h;
}

var tests = [ "straight_flush", "four_of_a_kind", "full_house", "flush", "straight", "three_of_a_kind", "two_pair", "one_pair", "hi_card" ];

function get_winners(my_players) {
 var winners;
 for (var i = 0; i < tests.length; i++) {
  winners = winners_helper(my_players, tests[i]);
  if (winners) {
   break;
  }
 }
 return winners;
}

function execute_test(string, player) {
 if (string === "test_straight_flush") {
  return test_straight_flush(player);
 }
 if (string === "test_four_of_a_kind") {
  return test_four_of_a_kind(player);
 }
 if (string === "test_full_house") {
  return test_full_house(player);
 }
 if (string === "test_flush") {
  return test_flush(player);
 }
 if (string === "test_straight") {
  return test_straight(player);
 }
 if (string === "test_three_of_a_kind") {
  return test_three_of_a_kind(player);
 }
 if (string === "test_two_pair") {
  return test_two_pair(player);
 }
 if (string === "test_one_pair") {
  return test_one_pair(player);
 }
 if (string === "test_hi_card") {
  return test_hi_card(player);
 }
 alert("execute_test() cannot tokenize " + string);
}

function execute_compare(string, hand_in, best_hand) {
 if (string === "compare_straight_flush") {
  return compare_straight_flush(hand_in, best_hand);
 }
 if (string === "compare_four_of_a_kind") {
  return compare_four_of_a_kind(hand_in, best_hand);
 }
 if (string === "compare_full_house") {
  return compare_full_house(hand_in, best_hand);
 }
 if (string === "compare_flush") {
  return compare_flush(hand_in, best_hand);
 }
 if (string === "compare_straight") {
  return compare_straight(hand_in, best_hand);
 }
 if (string === "compare_three_of_a_kind") {
  return compare_three_of_a_kind(hand_in, best_hand);
 }
 if (string === "compare_two_pair") {
  return compare_two_pair(hand_in, best_hand);
 }
 if (string === "compare_one_pair") {
  return compare_one_pair(hand_in, best_hand);
 }
 if (string === "compare_hi_card") {
  return compare_hi_card(hand_in, best_hand);
 }
 alert("execute_compare() cannot tokenize " + string);
}

function winners_helper(my_players, test) {
 var best;
 var winners = new Array(my_players.length);
 for (var i = 0; i < my_players.length; i++) {
  if (!my_players[i]) {
   continue;
  }
  var a = execute_test("test_" + test, my_players[i]);
  var num_needed = a["num_needed"];
  if (num_needed > 0 || num_needed == 0 && num_needed != "0") {
   continue;
  }
  if (typeof best === "undefined") {
   best = a;
   winners = new Array(my_players.length);
   winners[i] = a;
  } else {
   var comp = execute_compare("compare_" + test, a, best);
   if (comp == "a") {
    best = a;
    winners = new Array(my_players.length);
    winners[i] = a;
   } else if (comp == "b") {} else if (comp == "c") {
    winners[i] = a;
   }
  }
 }
 for (i = 0; i < winners.length; i++) {
  if (winners[i]) {
   return winners;
  }
 }
 return null;
}

function test_straight_flush(player) {
 var my_cards = group_cards(player);
 var the_suit = get_predominant_suit(my_cards);
 var working_cards = new Array(8);
 var working_index = 0;
 for (var i = 0; i < 7; i++) {
  if (get_suit(my_cards[i]) == the_suit) {
   var my_rank = get_rank(my_cards[i]);
   working_cards[working_index++] = my_rank;
   if (my_rank == 14) {
    working_cards[7] = 1;
   }
  }
 }
 for (i = 0; i < working_cards.length; i++) {
  if (working_cards[i] == null) {
   working_cards[i] = -1;
  }
 }
 working_cards.sort(compNum);
 var absolute_longest_stretch = 0;
 var absolute_hi_card = 0;
 var current_longest_stretch = 1;
 var current_hi_card = 0;
 for (i = 0; i < 8; i++) {
  var a = working_cards[i];
  var b = working_cards[i + 1];
  if (a && b && a - b == 1) {
   current_longest_stretch++;
   if (current_hi_card < 1) current_hi_card = a;
  } else if (a) {
   if (current_longest_stretch > absolute_longest_stretch) {
    absolute_longest_stretch = current_longest_stretch;
    if (current_hi_card < 1) current_hi_card = a;
    absolute_hi_card = current_hi_card;
   }
   current_longest_stretch = 1;
   current_hi_card = 0;
  }
 }
 var num_mine = 0;
 for (i = 0; i < absolute_longest_stretch; i++) {
  if (the_suit + (absolute_hi_card - i) == player.carda || the_suit + (absolute_hi_card - i) == player.cardb) num_mine++;
 }
 var hash_result = {};
 hash_result["straight_hi"] = absolute_hi_card;
 hash_result["num_needed"] = 5 - absolute_longest_stretch;
 hash_result["num_mine"] = num_mine;
 hash_result["hand_name"] = "Straight Flush";
 return hash_result;
}

function compare_straight_flush(a, b) {
 return compare_straight(a, b);
}

function test_four_of_a_kind(player) {
 var i;
 var my_cards = group_cards(player);
 var ranks = new Array(13);
 for (i = 0; i < 13; i++) {
  ranks[i] = 0;
 }
 for (i = 0; i < my_cards.length; i++) {
  ranks[get_rank(my_cards[i]) - 2]++;
 }
 var four = "";
 var kicker = "";
 for (i = 0; i < 13; i++) {
  if (ranks[i] == 4) {
   four = i + 2;
  } else if (ranks[i] > 0) {
   kicker = i + 2;
  }
 }
 var num_mine = 0;
 if (get_rank(player.carda) == four) {
  num_mine++;
 }
 if (get_rank(player.cardb) == four) {
  num_mine++;
 }
 var num_needed = 4;
 if (four) {
  num_needed = 0;
 }
 var hash_result = {};
 hash_result["rank"] = four;
 hash_result["kicker"] = kicker;
 hash_result["num_needed"] = num_needed;
 hash_result["num_mine"] = num_mine;
 hash_result["hand_name"] = "Four of a Kind";
 return hash_result;
}

function compare_four_of_a_kind(a, b) {
 var rank_a = a["rank"];
 var rank_b = b["rank"];
 if (rank_a > rank_b) return "a"; else if (rank_b > rank_a) return "b"; else {
  var kicker_a = a["kicker"];
  var kicker_b = b["kicker"];
  if (kicker_a > kicker_b) return "a"; else if (kicker_b > kicker_a) return "b"; else return "c";
 }
}

function test_full_house(player) {
 var my_cards = group_cards(player);
 var ranks = new Array(13);
 var i;
 for (i = 0; i < 13; i++) {
  ranks[i] = 0;
 }
 for (i = 0; i < my_cards.length; i++) {
  ranks[get_rank(my_cards[i]) - 2]++;
 }
 var three = "";
 var two = "";
 for (i = 0; i < 13; i++) {
  if (ranks[i] == 3) {
   if (three > two) {
    two = three;
   }
   three = i + 2;
  } else if (ranks[i] == 2) {
   two = i + 2;
  }
 }
 var num_needed = 5;
 var major_rank = "";
 var num_mine_major = 0;
 if (three) {
  num_needed -= 3;
  major_rank = three;
  if (get_rank(player.carda) == three) num_mine_major += 1;
  if (get_rank(player.cardb) == three) num_mine_major += 1;
 }
 var hash_result = {};
 hash_result["major_rank"] = major_rank;
 hash_result["num_mine_major"] = num_mine_major;
 var minor_rank = "";
 var num_mine_minor = 0;
 if (two) {
  num_needed -= 2;
  minor_rank = two;
  if (get_rank(player.carda) == two) num_mine_minor += 1;
  if (get_rank(player.cardb) == two) num_mine_minor += 1;
 }
 hash_result["minor_rank"] = minor_rank;
 hash_result["num_mine_minor"] = num_mine_minor;
 hash_result["num_mine"] = num_mine_minor + num_mine_major;
 hash_result["num_needed"] = num_needed;
 hash_result["hand_name"] = "Full House";
 return hash_result;
}

function compare_full_house(a, b) {
 var major_a = a["major_rank"];
 var major_b = b["major_rank"];
 if (major_a > major_b) return "a"; else if (major_b > major_a) return "b"; else {
  var minor_a = a["minor_rank"];
  var minor_b = b["minor_rank"];
  if (minor_a > minor_b) return "a"; else if (minor_b > minor_a) return "b"; else return "c";
 }
}

function test_flush(player) {
 var i;
 var my_cards = group_cards(player);
 var the_suit = get_predominant_suit(my_cards);
 var working_cards = new Array(7);
 var working_index = 0;
 var num_in_flush = 0;
 for (i = 0; i < my_cards.length; i++) {
  if (get_suit(my_cards[i]) == the_suit) {
   num_in_flush++;
   working_cards[working_index++] = get_rank(my_cards[i]);
  }
 }
 for (i = 0; i < working_cards.length; i++) {
  if (working_cards[i] == null) {
   working_cards[i] = -1;
  }
 }
 working_cards.sort(compNum);
 var hash_result = {};
 var num_mine = 0;
 for (i = 0; i < 5; i++) {
  var s = working_cards[i];
  if (!s) s = "";
  hash_result["flush_" + i] = s;
  if (the_suit + working_cards[i] == player.carda || the_suit + working_cards[i] == player.cardb) num_mine++;
 }
 hash_result["num_needed"] = 5 - num_in_flush;
 hash_result["num_mine"] = num_mine;
 hash_result["suit"] = the_suit;
 hash_result["hand_name"] = "Flush";
 return hash_result;
}

function compare_flush(a, b) {
 for (var i = 0; i < 5; i++) {
  var flush_a = a["flush_" + i];
  var flush_b = b["flush_" + i];
  if (flush_a > flush_b) {
   return "a";
  } else if (flush_b > flush_a) {
   return "b";
  }
 }
 return "c";
}

function test_straight(player) {
 var i;
 var my_cards = group_cards(player);
 var working_cards = new Array(8);
 var ranks = new Array(13);
 for (i = 0; i < 7; i++) {
  var my_rank = get_rank(my_cards[i]);
  if (ranks[my_rank - 2]) continue; else ranks[my_rank - 2] = 1;
  working_cards[i] = my_rank;
  if (my_rank == 14) {
   working_cards[7] = 1;
  }
 }
 for (i = 0; i < working_cards.length; i++) {
  if (working_cards[i] == null) {
   working_cards[i] = -1;
  }
 }
 working_cards.sort(compNum);
 var absolute_longest_stretch = 0;
 var absolute_hi_card = 0;
 var current_longest_stretch = 1;
 var current_hi_card = 0;
 for (i = 0; i < 8; i++) {
  var a = working_cards[i];
  var b = working_cards[i + 1];
  if (a && b && a - b == 1) {
   current_longest_stretch++;
   if (current_hi_card < 1) {
    current_hi_card = a;
   }
  } else if (a) {
   if (current_longest_stretch > absolute_longest_stretch) {
    absolute_longest_stretch = current_longest_stretch;
    if (current_hi_card < 1) {
     current_hi_card = a;
    }
    absolute_hi_card = current_hi_card;
   }
   current_longest_stretch = 1;
   current_hi_card = 0;
  }
 }
 var num_mine = 0;
 for (i = 0; i < absolute_longest_stretch; i++) {
  if (absolute_hi_card - i == get_rank(player.carda) || absolute_hi_card - i == get_rank(player.cardb)) {
   num_mine++;
  }
 }
 var hash_result = {};
 hash_result["straight_hi"] = absolute_hi_card;
 hash_result["num_needed"] = 5 - absolute_longest_stretch;
 hash_result["num_mine"] = num_mine;
 hash_result["hand_name"] = "Straight";
 return hash_result;
}

function compare_straight(a, b) {
 var hi_a = a["straight_hi"];
 var hi_b = b["straight_hi"];
 if (hi_a > hi_b) {
  return "a";
 } else if (hi_b > hi_a) {
  return "b";
 } else {
  return "c";
 }
}

function test_three_of_a_kind(player) {
 var i;
 var my_cards = group_cards(player);
 var ranks = new Array(13);
 for (i = 0; i < 13; i++) {
  ranks[i] = 0;
 }
 for (i = 0; i < my_cards.length; i++) {
  ranks[get_rank(my_cards[i]) - 2]++;
 }
 var three = "";
 var kicker_1 = "";
 var kicker_2 = "";
 for (i = 0; i < 13; i++) {
  if (ranks[i] == 3) {
   three = i + 2;
  } else if (ranks[i] == 1) {
   kicker_2 = kicker_1;
   kicker_1 = i + 2;
  } else if (ranks[i] > 1) {
   kicker_1 = i + 2;
   kicker_2 = i + 2;
  }
 }
 var num_mine = 0;
 if (get_rank(player.carda) == three) {
  num_mine++;
 }
 if (get_rank(player.cardb) == three) {
  num_mine++;
 }
 var num_needed = 3;
 if (three) {
  num_needed = 0;
 }
 var hash_result = {};
 hash_result["rank"] = three;
 hash_result["num_needed"] = num_needed;
 hash_result["num_mine"] = num_mine;
 hash_result["kicker_1"] = kicker_1;
 hash_result["kicker_2"] = kicker_2;
 hash_result["hand_name"] = "Three of a Kind";
 return hash_result;
}

function compare_three_of_a_kind(a, b) {
 var rank_a = a["rank"];
 var rank_b = b["rank"];
 if (rank_a > rank_b) {
  return "a";
 }
 if (rank_b > rank_a) {
  return "b";
 }
 var kicker_a = a["kicker_1"];
 var kicker_b = b["kicker_1"];
 if (kicker_a > kicker_b) {
  return "a";
 }
 if (kicker_b > kicker_a) {
  return "b";
 }
 kicker_a = a["kicker_2"];
 kicker_b = b["kicker_2"];
 if (kicker_a > kicker_b) {
  return "a";
 }
 if (kicker_b > kicker_a) {
  return "b";
 }
 return "c";
}

function test_two_pair(player) {
 var i;
 var my_cards = group_cards(player);
 var ranks = new Array(13);
 for (i = 0; i < 13; i++) ranks[i] = 0;
 for (i = 0; i < my_cards.length; i++) ranks[get_rank(my_cards[i]) - 2]++;
 var first = "";
 var second = "";
 var kicker = "";
 for (i = 12; i > -1; i--) {
  if (ranks[i] == 2) {
   if (!first) {
    first = i + 2;
   } else if (!second) {
    second = i + 2;
   } else if (!kicker) {
    kicker = i + 2;
   } else {
    break;
   }
  } else if (!kicker && ranks[i] > 0) {
   kicker = i + 2;
  }
 }
 var num_mine = 0;
 if (get_rank(player.carda) == first || get_rank(player.carda) == second) {
  num_mine++;
 }
 if (get_rank(player.cardb) == first || get_rank(player.cardb) == second) {
  num_mine++;
 }
 var num_needed = 2;
 if (second) num_needed = 0; else if (first) num_needed = 1; else num_needed = 2;
 var hash_result = {};
 hash_result["rank_1"] = first;
 hash_result["rank_2"] = second;
 hash_result["num_needed"] = num_needed;
 hash_result["num_mine"] = num_mine;
 hash_result["kicker"] = kicker;
 hash_result["hand_name"] = "Two Pair";
 return hash_result;
}

function compare_two_pair(a, b) {
 var rank_a = a["rank_1"];
 var rank_b = b["rank_1"];
 if (rank_a > rank_b) {
  return "a";
 }
 if (rank_b > rank_a) {
  return "b";
 }
 rank_a = a["rank_2"];
 rank_b = b["rank_2"];
 if (rank_a > rank_b) {
  return "a";
 }
 if (rank_b > rank_a) {
  return "b";
 }
 var kicker_a = a["kicker"];
 var kicker_b = b["kicker"];
 if (kicker_a > kicker_b) {
  return "a";
 }
 if (kicker_b > kicker_a) {
  return "b";
 }
 return "c";
}

function test_one_pair(player) {
 var i;
 var my_cards = group_cards(player);
 var ranks = new Array(13);
 for (i = 0; i < 13; i++) {
  ranks[i] = 0;
 }
 for (i = 0; i < my_cards.length; i++) {
  ranks[get_rank(my_cards[i]) - 2]++;
 }
 var pair = 0;
 var kicker_1 = "";
 var kicker_2 = "";
 var kicker_3 = "";
 for (i = 0; i < 13; i++) {
  if (ranks[i] == 2) {
   pair = i + 2;
  } else if (ranks[i] == 1) {
   kicker_3 = kicker_2;
   kicker_2 = kicker_1;
   kicker_1 = i + 2;
  } else if (ranks[i] > 2) {
   kicker_1 = i + 2;
   kicker_2 = i + 2;
   kicker_3 = i + 2;
  }
 }
 var num_mine = 0;
 if (get_rank(player.carda) == pair) num_mine++;
 if (get_rank(player.cardb) == pair) num_mine++;
 var num_needed = 1;
 if (pair) num_needed = 0;
 var hash_result = {};
 hash_result["rank"] = pair;
 hash_result["num_needed"] = num_needed;
 hash_result["num_mine"] = num_mine;
 hash_result["kicker_1"] = kicker_1;
 hash_result["kicker_2"] = kicker_2;
 hash_result["kicker_3"] = kicker_3;
 hash_result["hand_name"] = "One Pair";
 return hash_result;
}

function compare_one_pair(a, b) {
 var rank_a = a["rank"];
 var rank_b = b["rank"];
 if (rank_a > rank_b) {
  return "a";
 }
 if (rank_b > rank_a) {
  return "b";
 }
 var kicker_a = a["kicker_1"];
 var kicker_b = b["kicker_1"];
 if (kicker_a > kicker_b) {
  return "a";
 }
 if (kicker_b > kicker_a) {
  return "b";
 }
 kicker_a = a["kicker_2"];
 kicker_b = b["kicker_2"];
 if (kicker_a > kicker_b) {
  return "a";
 }
 if (kicker_b > kicker_a) {
  return "b";
 }
 kicker_a = a["kicker_3"];
 kicker_b = b["kicker_3"];
 if (kicker_a > kicker_b) {
  return "a";
 }
 if (kicker_b > kicker_a) {
  return "b";
 }
 return "c";
}

function test_hi_card(player) {
 var i;
 var my_cards = group_cards(player);
 var working_cards = new Array(my_cards.length);
 for (i = 0; i < working_cards.length; i++) {
  working_cards[i] = get_rank(my_cards[i]);
 }
 for (i = 0; i < working_cards.length; i++) {
  if (working_cards[i] == null) {
   working_cards[i] = -1;
  }
 }
 working_cards.sort(compNum);
 var hash_result = {};
 for (i = 0; i < 5; i++) {
  if (!working_cards[i]) {
   working_cards[i] = "";
  }
  hash_result["hi_card_" + i] = working_cards[i];
 }
 hash_result["num_needed"] = 0;
 hash_result["hand_name"] = "High Card";
 return hash_result;
}

function compare_hi_card(a, b) {
 for (var i = 0; i < 5; i++) {
  var hi_a = a["hi_card_" + i];
  var hi_b = b["hi_card_" + i];
  if (hi_a > hi_b) return "a";
  if (hi_b > hi_a) return "b";
 }
 return "c";
}

function get_suit(card) {
 if (card) {
  return card.substring(0, 1);
 }
 return "";
}

function get_rank(card) {
 if (card) {
  return card.substring(1) - 0;
 }
 return "";
}

function get_predominant_suit(my_cards) {
 var suit_count = [ 0, 0, 0, 0 ];
 for (var i = 0; i < my_cards.length; i++) {
  var s = get_suit(my_cards[i]);
  if (s == "c") suit_count[0]++; else if (s == "s") suit_count[1]++; else if (s == "h") suit_count[2]++; else if (s == "d") suit_count[3]++;
 }
 var suit_index = 0;
 if (suit_count[1] > suit_count[suit_index]) suit_index = 1;
 if (suit_count[2] > suit_count[suit_index]) suit_index = 2;
 if (suit_count[3] > suit_count[suit_index]) suit_index = 3;
 if (suit_index == 0) return "c";
 if (suit_index == 1) return "s";
 if (suit_index == 2) return "h";
 if (suit_index == 3) return "d";
 return "";
}

function group_cards(player) {
 var c = new Array(7);
 for (var i = 0; i < 5; i++) {
  c[i] = board[i];
 }
 c[5] = player.carda;
 c[6] = player.cardb;
 return c;
}

function compNum(a, b) {
 return b - a;
}

var P, HCONF, ID_CONF, CALL_LEVEL, BET_LEVEL, POT_LEVEL, BANKROLL;

var CALL, SMALL, MED, BIG, ALLIN;

var RANKA, RANKB;

var FOLD = 0;
var PK_TBL = null;
var PK_R = 0;
var PK_ACT = "";
var PK_NOTE = null;
var PK_VERD = "";
var PK_FD = 0;

function pk_rule(label, v) {
 PK_NOTE = {rule: label, tbl: PK_TBL, r: PK_R, act: PK_TBL ? PK_ACT : "", v: v};
 PK_TBL = null;
 return v;
}

var PK_OVER = false;
var PK_LOG = [];
var PK_T = EN ? {"streets": ["Preflop", "Flop", "Turn", "River"], "verd": {"GREAT": "great", "GOOD": "good", "MAYBE": "maybe", "PLAY BOARD": "plays the board", "": "no hand"}, "hs": "hand strength", "score": "starting-hand score", "fd": "has a flush draw", "pot": "pot", "call": "to call", "lv_call": "call", "lv_bet": "bet", "lv_pot": "pot", "lv_stack": "stack", "rule": "rule that fired", "fixed": "fixed rule, no randomness", "tbl": "probability table", "draw": "random draw", "rest": "rest", "pct_pre": "", "pct_post": "%", "hand": "Hand", "dflt": "none of the above (default)", "fold": "Fold", "check": "Check", "check_note": "the rule said FOLD but there is nothing to call", "callw": "Call", "raisew": "Raise", "total": "in total", "allin": "All in", "small": "raise below the minimum raise, calls", "tl": " TL", "head": "Latest decisions, newest first. The computer cards stay hidden until the hand ends.", "empty": "Panel on. When a computer player acts, the hand strength it computed, the pot, the amount to call, the rule that fired and the decision appear here."}
 : {"streets": ["Ön-flop", "Flop", "Turn", "River"], "verd": {"GREAT": "çok iyi", "GOOD": "iyi", "MAYBE": "belki", "PLAY BOARD": "masayı oynuyor", "": "el yok"}, "hs": "el gücü", "score": "başlangıç eli puanı", "fd": "renk çekişi var", "pot": "pot", "call": "görmek için", "lv_call": "görme", "lv_bet": "bahis", "lv_pot": "pot", "lv_stack": "kasa", "rule": "çalışan kural", "fixed": "sabit kural, rastgelelik yok", "tbl": "olasılık tablosu", "draw": "çekilen sayı", "rest": "kalan", "pct_pre": "%", "pct_post": "", "hand": "Eli", "dflt": "yukarıdakilerin hiçbiri (varsayılan)", "fold": "Çekil", "check": "Pas", "check_note": "kural FOLD dedi ama ödenecek tutar yok", "callw": "Gör", "raisew": "Artır", "total": "toplam", "allin": "Hepsi", "small": "artırma en küçük artırmadan az, gör", "tl": " TL", "head": "Son kararlar, yenisi üstte. Bilgisayarın kartları el bitene kadar gösterilmez.", "empty": "Panel açık. Bir bilgisayar oyuncusu oynadığında hesapladığı el gücü, pot, görmek için gereken tutar, çalışan kural ve kararı burada görünür."};

function pk_esc(s) {
 return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function pk_card(c) {
 if (!c) return "";
 var suits = {c: "♣︎", d: "♦︎", h: "♥︎", s: "♠︎"};
 return make_readable_rank(get_rank(c)) + (suits[get_suit(c)] || "");
}

function pk_table_html(e) {
 if (!e.tbl) return PK_T.fixed;
 var parts = e.tbl.split(",");
 var sum = 0;
 var out = [];
 for (var i = 0; i < parts.length; i++) {
  var kv = parts[i].split(":");
  var pc = kv[0] - 0;
  sum += pc;
  var txt = PK_T.pct_pre + pc + PK_T.pct_post + " " + kv[1];
  out.push(kv[1] == e.act ? "<span class='pk-hit'>" + txt + "</span>" : txt);
 }
 if (sum < 100) {
  var rt = PK_T.pct_pre + (100 - sum) + PK_T.pct_post + " FOLD";
  out.push(e.act == "FOLD" ? "<span class='pk-hit'>" + rt + "</span>" : rt);
 }
 var rr = Math.round(e.r * 100);
 return PK_T.tbl + ": " + out.join(" · ") + " &mdash; " + PK_T.draw + " " + PK_T.pct_pre + rr + PK_T.pct_post;
}

function pk_decision(e) {
 var t = "";
 if (e.kind == "fold") t = PK_T.fold;
 else if (e.kind == "call") {
  if (e.call == 0) {
   t = PK_T.check;
   if (e.act == "FOLD") t += " (" + PK_T.check_note + ")";
  } else t = PK_T.callw + " " + e.amt + PK_T.tl;
 } else if (e.kind == "small") t = PK_T.small + " " + e.amt + PK_T.tl;
 else if (e.kind == "allin") t = PK_T.allin + ": " + e.amt + PK_T.tl;
 else t = PK_T.raisew + ": " + PK_T.total + " " + e.amt + PK_T.tl + " (+" + (e.amt - e.call) + ")";
 if (e.act && e.act != "FOLD" && e.act != "CALL") t = e.act + " &rarr; " + t;
 return t;
}

function pk_row(e) {
 var shown = PK_OVER || e.hand < NUM_ROUNDS;
 var h = "<tr><td class='pk-who'><b>" + pk_esc(e.name) + "</b><br>" + PK_T.streets[e.street];
 if (shown) h += "<br>" + PK_T.hand + ": " + e.hole;
 h += "</td><td>";
 if (e.street == 0) h += PK_T.hs + " <b>" + e.hconf + "</b>/100";
 else {
  h += "<b>" + (e.verd || "-") + "</b> (" + PK_T.verd[e.verd] + ")";
  if (e.fd) h += "<br>" + PK_T.fd;
  h += "<br>" + PK_T.score + " " + e.hconf;
 }
 h += "</td><td>" + PK_T.pot + " <b>" + e.pot + "</b> &middot; " + PK_T.call + " <b>" + e.call + "</b><br>";
 h += PK_T.lv_call + " " + e.cl + " &middot; " + PK_T.lv_bet + " " + e.bl + " &middot; " + PK_T.lv_pot + " " + e.pl + " &middot; " + PK_T.lv_stack + " " + e.id;
 h += "</td><td><code>" + pk_esc(e.rule == "default" ? PK_T.dflt : e.rule) + "</code><br>" + pk_table_html(e);
 h += "</td><td class='pk-dec'>" + pk_decision(e) + "</td></tr>";
 return h;
}

function pk_render() {
 var box = document.getElementById("pk-why");
 if (!box || box.hidden) return;
 var h = "<p class='pk-head'>" + PK_T.head + "</p>";
 if (!PK_LOG.length) h += "<p class='pk-empty'>" + PK_T.empty + "</p>";
 else {
  h += "<table>";
  for (var i = 0; i < PK_LOG.length; i++) h += pk_row(PK_LOG[i]);
  h += "</table>";
 }
 box.innerHTML = h;
 box.scrollTop = 0;
}

function pk_record(x, kind, raw, b, n, pot, bank, minr, street) {
 try {
  var note = PK_NOTE || {};
  var e = {hand: NUM_ROUNDS, name: players[x].name, street: street, hconf: HCONF, verd: street ? PK_VERD : "", fd: street ? PK_FD : 0, pot: pot, call: n, cl: CALL_LEVEL, bl: BET_LEVEL, pl: POT_LEVEL, id: ID_CONF, rule: note.rule || "", tbl: note.tbl || null, r: note.r || 0, act: note.act || "", kind: kind, amt: Math.min(b, bank), raw: raw, bank: bank, hole: pk_card(players[x].carda) + " " + pk_card(players[x].cardb)};
  PK_LOG.unshift(e);
  if (PK_LOG.length > 60) PK_LOG.length = 60;
  PK_NOTE = null;
  pk_render();
 } catch (err) {
  PK_NOTE = null;
 }
}

function pk_reset() {
 PK_LOG = [];
 PK_OVER = false;
 pk_render();
}

function pk_hand_over() {
 PK_OVER = true;
 pk_render();
}

function bot_get_preflop_bet() {
 var num_players_playing_the_hand = internal_setup();
 PK_TBL = null;
 PK_VERD = "";
 PK_FD = 0;
 if ((HUMAN_GOES_ALL_IN || HUMAN_WINS_AGAIN > 1) && (HCONF > 60 || RANKA == RANKB || RANKA > 13 || RANKB > 13)) {
  var other_making_stand = 0;
  for (var i = 1; i < players.length; i++) {
   if (players[i].bankroll < 1 && players[i].status != "BUST") {
    other_making_stand = 1;
   }
  }
  if (other_making_stand < 1) {
   if (BET_LEVEL > 70) {
    return pk_rule("(HUMAN_GOES_ALL_IN || HUMAN_WINS_AGAIN > 1) && (HCONF > 60 || RANKA == RANKB || RANKA > 13 || RANKB > 13) · other_making_stand < 1 · BET_LEVEL > 70", internal_what_do_x("40:CALL,60:ALLIN"));
   }
   return pk_rule("(HUMAN_GOES_ALL_IN || HUMAN_WINS_AGAIN > 1) && (HCONF > 60 || RANKA == RANKB || RANKA > 13 || RANKB > 13) · other_making_stand < 1", internal_what_do_x("15:MED,40:SMALL,45:CALL"));
  }
  if (HCONF > 75) {
   return pk_rule("(HUMAN_GOES_ALL_IN || HUMAN_WINS_AGAIN > 1) && (HCONF > 60 || RANKA == RANKB || RANKA > 13 || RANKB > 13) · HCONF > 75", internal_what_do_x("15:MED,40:SMALL,45:CALL"));
  }
 }
 if (HCONF > 99) {
  if (POT_LEVEL > 75) return pk_rule("HCONF > 99 · POT_LEVEL > 75", internal_what_do_x("60:ALLIN,10:BIG,20:MED,5:SMALL,5:CALL"));
  if (num_players_playing_the_hand < 4) return pk_rule("HCONF > 99 · num_players_playing_the_hand < 4", internal_what_do_x("2:BIG,15:MED,33:SMALL,50:CALL"));
  return pk_rule("HCONF > 99", internal_what_do_x("2:ALLIN,8:BIG,40:MED,40:SMALL,10:CALL"));
 }
 if (HCONF > 90) {
  if (POT_LEVEL > 50) return pk_rule("HCONF > 90 · POT_LEVEL > 50", internal_what_do_x("15:ALLIN,35:BIG,30:MED,15:SMALL,5:CALL"));
  if (num_players_playing_the_hand > 3) return pk_rule("HCONF > 90 · num_players_playing_the_hand > 3", internal_what_do_x("5:ALLIN,15:BIG,35:MED,35:SMALL,10:CALL"));
  return pk_rule("HCONF > 90", internal_what_do_x("2:ALLIN,6:BIG,15:MED,55:SMALL,22:CALL"));
 }
 if (HCONF > 80) {
  if (POT_LEVEL > 50) {
   if (ID_CONF == "LO") return pk_rule("HCONF > 80 · POT_LEVEL > 50 · ID_CONF == 'LO'", internal_what_do_x("100:ALLIN"));
   return pk_rule("HCONF > 80 · POT_LEVEL > 50", internal_what_do_x("100:CALL"));
  }
  return pk_rule("HCONF > 80", internal_what_do_x("5:ALLIN,15:BIG,15:MED,30:SMALL,35:CALL"));
 }
 if (P.subtotal_bet > 0 && CALL_LEVEL < 40) {
  if (HCONF > 20 || RANKA > 10 || RANKB > 10) return pk_rule("P.subtotal_bet > 0 && CALL_LEVEL < 40 · HCONF > 20 || RANKA > 10 || RANKB > 10", internal_what_do_x("5:SMALL,95:CALL"));
 }
 if (HCONF > 70) {
  if (POT_LEVEL > 75) {
   if (ID_CONF == "LO") return pk_rule("HCONF > 70 · POT_LEVEL > 75 · ID_CONF == 'LO'", internal_what_do_x("100:ALLIN"));
   return pk_rule("HCONF > 70 · POT_LEVEL > 75", internal_what_do_x("100:CALL"));
  }
  if (POT_LEVEL > 50) {
   if (ID_CONF == "LO") return pk_rule("HCONF > 70 · POT_LEVEL > 50 · ID_CONF == 'LO'", internal_what_do_x("50:ALLIN,50:BIG"));
   return pk_rule("HCONF > 70 · POT_LEVEL > 50", internal_what_do_x("100:CALL"));
  }
  if (num_players_playing_the_hand > 3) return pk_rule("HCONF > 70 · num_players_playing_the_hand > 3", internal_what_do_x("5:ALLIN,15:BIG,30:MED,30:SMALL,20:CALL"));
  return pk_rule("HCONF > 70", internal_what_do_x("2:ALLIN,7:BIG,35:MED,36:SMALL,20:CALL"));
 }
 if (HCONF > 60) {
  if (POT_LEVEL > 75) {
   if (ID_CONF == "LO") return pk_rule("HCONF > 60 · POT_LEVEL > 75 · ID_CONF == 'LO'", internal_what_do_x("100:ALLIN"));
   if (CALL_LEVEL < 70) return pk_rule("HCONF > 60 · POT_LEVEL > 75 · CALL_LEVEL < 70", CALL);
   if (ID_CONF == "HI") return pk_rule("HCONF > 60 · POT_LEVEL > 75 · ID_CONF == 'HI'", internal_what_do_x("25:CALL"));
   return pk_rule("HCONF > 60 · POT_LEVEL > 75", internal_what_do_x("34:CALL"));
  }
  if (POT_LEVEL > 50) {
   if (ID_CONF == "LO") return pk_rule("HCONF > 60 · POT_LEVEL > 50 · ID_CONF == 'LO'", internal_what_do_x("75:ALLIN,25:BIG"));
   if (CALL_LEVEL < 70) return pk_rule("HCONF > 60 · POT_LEVEL > 50 · CALL_LEVEL < 70", CALL);
   return pk_rule("HCONF > 60 · POT_LEVEL > 50", internal_what_do_x("65:CALL"));
  }
  if (num_players_playing_the_hand > 3) return pk_rule("HCONF > 60 · num_players_playing_the_hand > 3", internal_what_do_x("3:ALLIN,17:BIG,30:MED,30:SMALL,20:CALL"));
  return pk_rule("HCONF > 60", internal_what_do_x("1:ALLIN,2:BIG,7:MED,40:SMALL,50:CALL"));
 }
 if (HCONF > 50) {
  if (POT_LEVEL > 75) {
   if (CALL_LEVEL < 40) return pk_rule("HCONF > 50 · POT_LEVEL > 75 · CALL_LEVEL < 40", CALL);
   return pk_rule("HCONF > 50 · POT_LEVEL > 75", FOLD);
  }
  if (POT_LEVEL > 50) {
   if (CALL_LEVEL < 40) return pk_rule("HCONF > 50 · POT_LEVEL > 50 · CALL_LEVEL < 40", CALL);
   return pk_rule("HCONF > 50 · POT_LEVEL > 50", internal_what_do_x("1:ALLIN,8:CALL"));
  }
  return pk_rule("HCONF > 50", internal_what_do_x("1:ALLIN,1:BIG,5:MED,20:SMALL,73:CALL"));
 }
 if (HCONF > 40) {
  if (BET_LEVEL > 40) {
   if (CALL_LEVEL < 40) return pk_rule("HCONF > 40 · BET_LEVEL > 40 · CALL_LEVEL < 40", CALL);
   return pk_rule("HCONF > 40 · BET_LEVEL > 40", FOLD);
  }
  if (BET_LEVEL > 30) {
   if (CALL_LEVEL < 30) return pk_rule("HCONF > 40 · BET_LEVEL > 30 · CALL_LEVEL < 30", CALL);
   if (ID_CONF == "LO") return pk_rule("HCONF > 40 · BET_LEVEL > 30 · ID_CONF == 'LO'", internal_what_do_x("24:CALL"));
   return pk_rule("HCONF > 40 · BET_LEVEL > 30", internal_what_do_x("37:CALL"));
  }
  return pk_rule("HCONF > 40", internal_what_do_x("1:ALLIN,1:BIG,19:SMALL,79:CALL"));
 }
 if (HCONF > 30) {
  if (BET_LEVEL > 40) {
   if (CALL_LEVEL < 30) return pk_rule("HCONF > 30 · BET_LEVEL > 40 · CALL_LEVEL < 30", CALL);
   return pk_rule("HCONF > 30 · BET_LEVEL > 40", FOLD);
  }
  if (BET_LEVEL > 30) {
   if (CALL_LEVEL < 30) return pk_rule("HCONF > 30 · BET_LEVEL > 30 · CALL_LEVEL < 30", internal_what_do_x("15:SMALL,85:CALL"));
   if (ID_CONF == "LO") return pk_rule("HCONF > 30 · BET_LEVEL > 30 · ID_CONF == 'LO'", internal_what_do_x("1:CALL"));
   return pk_rule("HCONF > 30 · BET_LEVEL > 30", internal_what_do_x("20:CALL"));
  }
  return pk_rule("HCONF > 30", internal_what_do_x("1:ALLIN,1:BIG,9:SMALL,89:CALL"));
 }
 if (HCONF > 20) {
  if (BET_LEVEL > 30) {
   if (CALL_LEVEL < 30) return pk_rule("HCONF > 20 · BET_LEVEL > 30 · CALL_LEVEL < 30", CALL);
   return pk_rule("HCONF > 20 · BET_LEVEL > 30", FOLD);
  }
  if (BET_LEVEL > 20) {
   if (CALL_LEVEL < 20) return pk_rule("HCONF > 20 · BET_LEVEL > 20 · CALL_LEVEL < 20", CALL);
   if (ID_CONF == "LO") return pk_rule("HCONF > 20 · BET_LEVEL > 20 · ID_CONF == 'LO'", internal_what_do_x("1:CALL"));
   return pk_rule("HCONF > 20 · BET_LEVEL > 20", internal_what_do_x("20:CALL"));
  }
  return pk_rule("HCONF > 20", internal_what_do_x("1:ALLIN,99:CALL"));
 }
 if (CALL_LEVEL > 20) return pk_rule("CALL_LEVEL > 20", FOLD);
 if (CALL_LEVEL > 10) {
  if (ID_CONF == "LO") return pk_rule("CALL_LEVEL > 10 · ID_CONF == 'LO'", internal_what_do_x("20:CALL"));
  return pk_rule("CALL_LEVEL > 10", internal_what_do_x("1:MED,40:CALL"));
 }
 if (CALL_LEVEL > 5) {
  if (ID_CONF == "LO") return pk_rule("CALL_LEVEL > 5 · ID_CONF == 'LO'", internal_what_do_x("1:BIG,15:CALL"));
  return pk_rule("CALL_LEVEL > 5", internal_what_do_x("35:CALL"));
 }
 if (ID_CONF == "LO") return pk_rule("ID_CONF == 'LO'", internal_what_do_x("1:ALLIN,79:CALL"));
 return pk_rule("default", CALL);
}

var hole_rankings = "AA:100,KK:96,QQ:95,JJ:93,AKs:94," + "TT:86,AQs:85,AJs:84,KQs:84,AK:85," + "99:76,JTs:75,QJs:75,KJs:74,ATs:74,AQ:73," + "T9s:66,KQ:66,88:66,QTs:65,98s:64,J9s:65,AJ:65,KTs:65," + "77:56,87s:55,Q9s:55,T8s:54,KJ:55,QJ:54,JT:54,76s:53,97s:53,Axs:54,65s:53," + "66:46,AT:46,55:45,86s:44,KT:45,QT:44,54s:45,K9s:45,J8s:44,75s:43," + "44:36,J9:35,64s:33,T9:34,53s:33,33:35,98:34,43s:34,22:34,Kxs:34,T7s:33,Q8s:33," + "87:26,A9:26,Q9:25,76:25,42s:23,32s:23,96s:23,85s:22,J8:22,J7s:22,65:22,54:22,74s:21,K9:22,T8:21,";

function internal_get_hole_ranking() {
 var player = players[current_bettor_index];
 var a = player.carda;
 var b = player.cardb;
 var n_rank_a = get_rank(a);
 var n_rank_b = get_rank(b);
 if (n_rank_b > n_rank_a) {
  a = player.cardb;
  b = player.carda;
  n_rank_a = get_rank(a);
  n_rank_b = get_rank(b);
 }
 var r_rank_a = internal_my_make_readable_rank(n_rank_a);
 var r_rank_b = internal_my_make_readable_rank(n_rank_b);
 var suited = "";
 if (get_suit(a) == get_suit(b)) suited = "s";
 var h = "";
 if (n_rank_a == n_rank_b) h = "" + r_rank_a + "" + r_rank_b; else h = "" + r_rank_a + "" + r_rank_b + suited;
 var q = internal_lookup_hole_ranking(h);
 if (!q) {
  h = "" + r_rank_a + "x" + suited;
  q = internal_lookup_hole_ranking(h);
 }
 return q;
}

function internal_my_make_readable_rank(r) {
 var rank = make_readable_rank(r);
 if (rank == 10) rank = "T";
 return rank;
}

function internal_lookup_hole_ranking(h) {
 var i = hole_rankings.indexOf(h + ":");
 if (i < 0) return 0;
 var j = hole_rankings.indexOf(",", i);
 var r = hole_rankings.substring(i + h.length + 1, j);
 return r - 0;
}

function bot_get_postflop_bet() {
 var dummy = internal_setup();
 PK_TBL = null;
 PK_VERD = "";
 PK_FD = 0;
 var ROUND = 3;
 if (board[4]) ROUND = 5; else if (board[3]) ROUND = 4;
 if (P.subtotal_bet > 0) {
  if (HCONF > 20 || RANKA > 10 || RANKB > 10) {
   if (CALL_LEVEL < 40 && ROUND < 4 || CALL_LEVEL < 30 && ROUND < 5) return pk_rule("P.subtotal_bet > 0 · HCONF > 20 || RANKA > 10 || RANKB > 10 · CALL_LEVEL < 40 && ROUND < 4 || CALL_LEVEL < 30 && ROUND < 5", CALL);
  }
 }
 var VERDICT = "";
 var STRAIGHT_FLUSH = test_straight_flush(P);
 var FOUR_OF_A_KIND = test_four_of_a_kind(P);
 var FULL_HOUSE = test_full_house(P);
 var FLUSH = test_flush(P);
 var STRAIGHT = test_straight(P);
 var THREE_OF_A_KIND = test_three_of_a_kind(P);
 var TWO_PAIR = test_two_pair(P);
 var ONE_PAIR = test_one_pair(P);
 var FLUSH_DRAW = 0;
 if (ROUND < 5) {
  if (FLUSH["num_needed"] == 1) {
   var suit = FLUSH["suit"];
   if (P.carda.substring(0, 1) == suit || P.cardb.substring(0, 1) == suit) FLUSH_DRAW = 1;
  }
 }
 if (STRAIGHT_FLUSH["num_needed"] < 1) {
  if (STRAIGHT_FLUSH["num_mine"] > 0) VERDICT = "GREAT"; else VERDICT = "PLAY BOARD";
 }
 if (VERDICT == "" && FOUR_OF_A_KIND["num_needed"] < 1) {
  if (FOUR_OF_A_KIND["num_mine"] > 0) VERDICT = "GREAT"; else {
   VERDICT = "PLAY BOARD";
  }
 }
 if (VERDICT == "" && FULL_HOUSE["num_needed"] < 1) {
  if (FULL_HOUSE["num_mine"] > 0) VERDICT = "GREAT"; else VERDICT = "PLAY BOARD";
 }
 if (VERDICT == "" && FLUSH["num_needed"] < 1) {
  var num_mine = FLUSH["num_mine"];
  if (num_mine > 1) VERDICT = "GREAT"; else if (num_mine > 0) {
   var rank = 0;
   if (P.carda.substring(0, 1) == FLUSH["suit"]) rank = RANKA; else rank = RANKB;
   if (rank < 11) VERDICT = "GOOD"; else VERDICT = "GREAT";
  } else VERDICT = "MAYBE";
 }
 if (VERDICT == "" && STRAIGHT["num_needed"] < 1) {
  if (STRAIGHT["num_mine"] > 0) VERDICT = "GREAT"; else VERDICT = "PLAY BOARD";
  if (internal_exists_flush_potential() < 3) VERDICT = "MAYBE";
 }
 if (VERDICT == "" && THREE_OF_A_KIND["num_needed"] < 1) {
  if (THREE_OF_A_KIND["num_mine"] > 0) VERDICT = "GREAT"; else {
   var k1 = THREE_OF_A_KIND["kicker_1"];
   var k2 = THREE_OF_A_KIND["kicker_2"];
   if (k1 == RANKA && k2 == RANKB || k1 == RANKB && k2 == RANKA) VERDICT = "GREAT"; else if (k1 == RANKA || k1 == RANKB) VERDICT = "GOOD"; else if (k1 > 11 && k2 > 9) VERDICT = "GOOD"; else VERDICT = "MAYBE";
  }
  if (internal_exists_flush_potential() < 3) {
   VERDICT = "MAYBE";
  }
  if (internal_exists_straight_potential() < 2) {
   VERDICT = "MAYBE";
  }
 }
 if (VERDICT == "" && TWO_PAIR["num_needed"] < 1) {
  num_mine = TWO_PAIR["num_mine"];
  if (num_mine > 1) {
   if (RANKA == RANKB) {
    VERDICT = "GOOD";
   } else {
    VERDICT = "GREAT";
   }
  } else if (num_mine > 0) {
   if (ROUND < 4) {
    VERDICT = "GREAT";
   } else {
    rank = TWO_PAIR["rank_1"];
    if (rank != RANKA && rank != RANKB) {
     rank = TWO_PAIR["rank_2"];
    }
    if (rank < 10) {
     VERDICT = "MAYBE";
    } else {
     VERDICT = "GOOD";
    }
   }
  } else {
   var kick = TWO_PAIR["kicker"];
   if (kick == RANKA || kick == RANKB || kick > 10) {
    VERDICT = "PLAY BOARD";
   } else {
    VERDICT = "MAYBE";
   }
  }
  if (internal_exists_flush_potential() < 3) {
   VERDICT = "MAYBE";
  }
  if (internal_exists_straight_potential() < 2) {
   VERDICT = "MAYBE";
  }
 }
 if (VERDICT == "" && ONE_PAIR["num_needed"] < 1) {
  if (ONE_PAIR["num_mine"] > 0) {
   var my_rank = ONE_PAIR["rank"];
   var num_overcards = 0;
   for (var i = 0; i < board.length; i++) {
    if (board[i] && get_rank(board[i]) > my_rank) num_overcards++;
   }
   if (num_overcards < 1) {
    VERDICT = "GOOD";
    if (my_rank > 11) {
     VERDICT = "GREAT";
    }
   } else if (num_overcards < 2) {
    VERDICT = "MAYBE";
    if (my_rank > 7) {
     VERDICT = "GOOD";
    }
   } else {
    VERDICT = "MAYBE";
   }
   if (internal_exists_flush_potential() < 3) {
    VERDICT = "MAYBE";
   }
   if (internal_exists_straight_potential() < 2) {
    VERDICT = "MAYBE";
   }
  }
 }
 PK_VERD = VERDICT;
 PK_FD = FLUSH_DRAW;
 if ((HUMAN_GOES_ALL_IN || HUMAN_WINS_AGAIN > 1) && (VERDICT == "GREAT" || VERDICT == "GOOD" || VERDICT == "MAYBE" || RANKA == RANKB)) {
  var other_making_stand = 0;
  for (var index = 1; index < players.length; index++) {
   if (players[index].bankroll < 1 && players[index].status != "BUST") {
    other_making_stand = 1;
   }
   break;
  }
  if (other_making_stand < 1) {
   if (BET_LEVEL > 70) {
    return pk_rule("(HUMAN_GOES_ALL_IN || HUMAN_WINS_AGAIN > 1) && (VERDICT == 'GREAT' || VERDICT == 'GOOD' || VERDICT == 'MAYBE' || RANKA == RANKB) · other_making_stand < 1 · BET_LEVEL > 70", internal_what_do_x("40:CALL,60:ALLIN"));
   }
   return pk_rule("(HUMAN_GOES_ALL_IN || HUMAN_WINS_AGAIN > 1) && (VERDICT == 'GREAT' || VERDICT == 'GOOD' || VERDICT == 'MAYBE' || RANKA == RANKB) · other_making_stand < 1", internal_what_do_x("10:MED,40:SMALL,50:CALL"));
  }
  if (VERDICT == "GREAT" || VERDICT == "GOOD") {
   return pk_rule("(HUMAN_GOES_ALL_IN || HUMAN_WINS_AGAIN > 1) && (VERDICT == 'GREAT' || VERDICT == 'GOOD' || VERDICT == 'MAYBE' || RANKA == RANKB) · VERDICT == 'GREAT' || VERDICT == 'GOOD'", internal_what_do_x("10:MED,40:SMALL,50:CALL"));
  }
 }
 if (VERDICT == "GREAT") {
  if (ROUND < 5) {
   return pk_rule("VERDICT == 'GREAT' · ROUND < 5", internal_what_do_x("5:ALLIN,5:BIG,25:MED,45:SMALL,20:CALL"));
  }
  return pk_rule("VERDICT == 'GREAT'", internal_what_do_x("30:ALLIN,40:BIG,30:MED"));
 }
 if (VERDICT == "GOOD") {
  if (ROUND < 4) {
   if (BET_LEVEL > 79) {
    if (CALL_LEVEL < 70 || FLUSH_DRAW) return pk_rule("VERDICT == 'GOOD' · ROUND < 4 · BET_LEVEL > 79 · CALL_LEVEL < 70 || FLUSH_DRAW", CALL);
    return pk_rule("VERDICT == 'GOOD' · ROUND < 4 · BET_LEVEL > 79", internal_what_do_x("59:CALL"));
   }
   if (P.subtotal_bet > 0) return pk_rule("VERDICT == 'GOOD' · ROUND < 4 · P.subtotal_bet > 0", internal_what_do_x("1:ALLIN,2:BIG,5:MED,20:SMALL,72:CALL"));
   return pk_rule("VERDICT == 'GOOD' · ROUND < 4", internal_what_do_x("3:ALLIN,40:BIG,42:MED,10:SMALL,5:CALL"));
  }
  if (BET_LEVEL < 50) {
   if (P.subtotal_bet > 0) return pk_rule("VERDICT == 'GOOD' · BET_LEVEL < 50 · P.subtotal_bet > 0", internal_what_do_x("1:BIG,3:MED,21:SMALL,75:CALL"));
   return pk_rule("VERDICT == 'GOOD' · BET_LEVEL < 50", internal_what_do_x("10:BIG,20:MED,50:SMALL,20:CALL"));
  }
  if (BET_LEVEL < 80) {
   if (CALL_LEVEL < 50) return pk_rule("VERDICT == 'GOOD' · BET_LEVEL < 80 · CALL_LEVEL < 50", CALL);
   return pk_rule("VERDICT == 'GOOD' · BET_LEVEL < 80", internal_what_do_x("65:CALL"));
  }
  if (CALL_LEVEL < 70) return pk_rule("VERDICT == 'GOOD' · CALL_LEVEL < 70", CALL);
  if (ROUND < 5) return pk_rule("VERDICT == 'GOOD' · ROUND < 5", internal_what_do_x("35:CALL"));
  return pk_rule("VERDICT == 'GOOD'", internal_what_do_x("25:CALL"));
 }
 if (VERDICT == "MAYBE") {
  if (BET_LEVEL < 50) {
   if (CALL > 0) return pk_rule("VERDICT == 'MAYBE' · BET_LEVEL < 50 · CALL > 0", internal_what_do_x("5:MED,15:SMALL,80:CALL"));
   return pk_rule("VERDICT == 'MAYBE' · BET_LEVEL < 50", internal_what_do_x("5:BIG,20:MED,50:SMALL,25:CALL"));
  }
  if (BET_LEVEL < 70) {
   if (ROUND < 4 && FLUSH_DRAW) return pk_rule("VERDICT == 'MAYBE' · BET_LEVEL < 70 · ROUND < 4 && FLUSH_DRAW", CALL);
   if (CALL_LEVEL < 40) return pk_rule("VERDICT == 'MAYBE' · BET_LEVEL < 70 · CALL_LEVEL < 40", CALL);
   if (ID_CONF == "LO") {
    if (ROUND < 4) return pk_rule("VERDICT == 'MAYBE' · BET_LEVEL < 70 · ID_CONF == 'LO' · ROUND < 4", internal_what_do_x("35:CALL"));
    if (ROUND < 5) return pk_rule("VERDICT == 'MAYBE' · BET_LEVEL < 70 · ID_CONF == 'LO' · ROUND < 5", internal_what_do_x("65:CALL"));
    return pk_rule("VERDICT == 'MAYBE' · BET_LEVEL < 70 · ID_CONF == 'LO'", internal_what_do_x("89:CALL"));
   }
   if (ROUND < 4) return pk_rule("VERDICT == 'MAYBE' · BET_LEVEL < 70 · ROUND < 4", internal_what_do_x("61:CALL"));
   if (ROUND < 5) return pk_rule("VERDICT == 'MAYBE' · BET_LEVEL < 70 · ROUND < 5", internal_what_do_x("31:CALL"));
   return pk_rule("VERDICT == 'MAYBE' · BET_LEVEL < 70", internal_what_do_x("19:CALL"));
  }
  if (CALL_LEVEL < 40) return pk_rule("VERDICT == 'MAYBE' · CALL_LEVEL < 40", CALL);
  if (ROUND < 4) {
   if (CALL_LEVEL < 50) return pk_rule("VERDICT == 'MAYBE' · ROUND < 4 · CALL_LEVEL < 50", CALL);
   return pk_rule("VERDICT == 'MAYBE' · ROUND < 4", internal_what_do_x("50:CALL"));
  }
  return pk_rule("VERDICT == 'MAYBE'", internal_what_do_x("11:CALL"));
 }
 if (FLUSH_DRAW) {
  if (ROUND < 4) return pk_rule("FLUSH_DRAW · ROUND < 4", internal_what_do_x("20:MED,40:SMALL,40:CALL"));
  if (ROUND < 5) {
   if (CALL < 1) return pk_rule("FLUSH_DRAW · ROUND < 5 · CALL < 1", internal_what_do_x("10:MED,90:SMALL"));
   if (CALL_LEVEL < 40) return pk_rule("FLUSH_DRAW · ROUND < 5 · CALL_LEVEL < 40", CALL);
   return pk_rule("FLUSH_DRAW · ROUND < 5", internal_what_do_x("33:CALL"));
  }
 }
 if (VERDICT == "PLAY BOARD") {
  return pk_rule("VERDICT == 'PLAY BOARD'", CALL);
 }
 var hi_rank = RANKA;
 if (RANKA < RANKB) {
  hi_rank = RANKB;
 }
 if (HCONF > 80) {
  if (CALL < 1) {
   if (ROUND < 5) return pk_rule("HCONF > 80 · CALL < 1 · ROUND < 5", internal_what_do_x("10:MED,80:SMALL,10:CALL"));
   return pk_rule("HCONF > 80 · CALL < 1", internal_what_do_x("20:MED,70:SMALL,10:CALL"));
  }
  if (CALL_LEVEL < 50) return pk_rule("HCONF > 80 · CALL_LEVEL < 50", CALL);
  if (CALL_LEVEL < 70 && ROUND < 5) return pk_rule("HCONF > 80 · CALL_LEVEL < 70 && ROUND < 5", CALL);
  if (CALL_LEVEL < 80 && ROUND < 4) return pk_rule("HCONF > 80 · CALL_LEVEL < 80 && ROUND < 4", CALL);
  return pk_rule("HCONF > 80", FOLD);
 }
 if (HCONF > 70) {
  if (CALL < 1) {
   if (ROUND < 5) return pk_rule("HCONF > 70 · CALL < 1 · ROUND < 5", internal_what_do_x("10:MED,75:SMALL,15:CALL"));
   return pk_rule("HCONF > 70 · CALL < 1", internal_what_do_x("10:MED,80:SMALL,10:CALL"));
  }
  if (CALL_LEVEL < 40) return pk_rule("HCONF > 70 · CALL_LEVEL < 40", CALL);
  if (CALL_LEVEL < 50) return pk_rule("HCONF > 70 · CALL_LEVEL < 50", internal_what_do_x("50:CALL"));
  return pk_rule("HCONF > 70", FOLD);
 }
 if (hi_rank > 13 || HCONF > 50) {
  if (CALL < 1) {
   if (ROUND < 5) return pk_rule("hi_rank > 13 || HCONF > 50 · CALL < 1 · ROUND < 5", internal_what_do_x("5:MED,75:SMALL,20:CALL"));
   return pk_rule("hi_rank > 13 || HCONF > 50 · CALL < 1", internal_what_do_x("5:MED,75:SMALL,20:CALL"));
  }
  if (CALL_LEVEL < 30) return pk_rule("hi_rank > 13 || HCONF > 50 · CALL_LEVEL < 30", CALL);
  if (CALL_LEVEL < 40 && ROUND < 4) return pk_rule("hi_rank > 13 || HCONF > 50 · CALL_LEVEL < 40 && ROUND < 4", CALL);
  return pk_rule("hi_rank > 13 || HCONF > 50", FOLD);
 }
 if (CALL < 1) {
  if (ROUND < 5) return pk_rule("CALL < 1 · ROUND < 5", internal_what_do_x("20:SMALL,80:CALL"));
  return pk_rule("CALL < 1", internal_what_do_x("5:MED,70:SMALL,25:CALL"));
 }
 if (CALL_LEVEL < 20) return pk_rule("CALL_LEVEL < 20", CALL);
 if (CALL_LEVEL < 30) return pk_rule("CALL_LEVEL < 30", internal_what_do_x("10:SMALL,20:CALL"));
 return pk_rule("default", FOLD);
}

function internal_exists_flush_potential() {
 var the_hash = test_flush(new player);
 return the_hash["num_needed"];
}

function internal_exists_straight_potential() {
 var the_hash = test_straight(new player);
 return the_hash["num_needed"];
}

function internal_setup() {
 P = players[current_bettor_index];
 CALL = current_bet_amount - P.subtotal_bet;
 RANKA = get_rank(P.carda);
 RANKB = get_rank(P.cardb);
 HCONF = internal_get_hole_ranking();
 CALL_LEVEL = internal_get_bet_level(CALL);
 BET_LEVEL = internal_get_bet_level(current_bet_amount);
 POT_LEVEL = internal_get_pot_level();
 BANKROLL = P.bankroll;
 var total_bankrolls = get_pot_size();
 var number_of_players_in_game = 0;
 var num_players_playing_the_hand = 0;
 for (var i = 0; i < players.length; i++) {
  total_bankrolls += players[i].bankroll;
  if (players[i].status != "BUST") {
   number_of_players_in_game++;
   if (players[i].status != "FOLD") {
    num_players_playing_the_hand++;
   }
  }
 }
 ID_CONF = "MID";
 var avg_bankroll = total_bankrolls / number_of_players_in_game;
 if (BANKROLL < avg_bankroll / 2) ID_CONF = "LO";
 if (BANKROLL > avg_bankroll * 1.5) ID_CONF = "HI";
 SMALL = CALL + BIG_BLIND * 2;
 if (POT_LEVEL > 40) SMALL += 5;
 if (number_of_players_in_game > 3) {
  MED = CALL + BIG_BLIND * 4;
  BIG = CALL + BIG_BLIND * 10;
 } else {
  SMALL += 5;
  MED = internal_round5(CALL + .1 * BANKROLL);
  BIG = internal_round5(CALL + .2 * BANKROLL);
 }
 ALLIN = BANKROLL;
 return num_players_playing_the_hand;
}

function internal_tokenize_string(string) {
 if (string === "FOLD") {
  return FOLD;
 }
 if (string === "CALL") {
  return CALL;
 }
 if (string === "SMALL") {
  return SMALL;
 }
 if (string === "MED") {
  return MED;
 }
 if (string === "BIG") {
  return BIG;
 }
 if (string === "ALLIN") {
  return ALLIN;
 }
 alert("internal_tokenize_string() cannot tokenize " + string);
}

function internal_what_do_x(q, r) {
 PK_TBL = q;
 q += ",";
 if (!r) r = Math.random();
 PK_R = r;
 var p = 0;
 while (1) {
  var a = q.indexOf(":");
  var b = q.indexOf(",", a);
  if (a < 0 || b < 0) {
   PK_ACT = "FOLD";
   return FOLD;
  }
  var probability = (q.substring(0, a) - 0) / 100;
  var action = q.substring(a + 1, b);
  q = q.substring(b + 1);
  p += probability;
  if (r <= p) {
   PK_ACT = action;
   return internal_tokenize_string(action);
  }
 }
}

function internal_round5(n) {
 if (n < 5) return 5;
 var s = "" + n;
 var i = s.indexOf(".");
 if (i > 0) s = s.substring(0, i);
 n = s - 0;
 while (n % 5 != 0) n++;
 return n;
}

function internal_get_bet_level(b) {
 var size = b / P.bankroll;
 if (size <= .015 || b <= 5) return 5;
 if (size <= .02 || b <= 10) return 10;
 if (size <= .03 || b <= 15) return 20;
 if (size <= .06 || b <= 30) return 30;
 if (size <= .12 || b <= 60) return 40;
 if (size <= .21 || b <= 100) return 50;
 if (size <= .35 || b <= 150) return 70;
 if (size <= .41 || b <= 200) return 80;
 return 100;
}

function internal_get_pot_level() {
 var p = get_pot_size();
 var b = players[current_bettor_index].bankroll;
 if (p > .5 * b) {
  return 100;
 }
 if (p > .25 * b) {
  return 51;
 }
 return 1;
}

/* ---------- ekran ---------- */
var GUI_RANKS = { 11: "J", 12: "Q", 13: "K", 14: "A" };
var GUI_SUITS = { c: "♣\uFE0E", d: "♦\uFE0E", h: "♥\uFE0E", s: "♠\uFE0E" };
var body = root.querySelector(".agt-oyun__body");
var CARD2 = '<span class="pk-hole"><span class="pk-card"></span><span class="pk-card"></span></span>';

body.innerHTML = '<div class="pk-room"><div class="pk-table"><div class="pk-felt"></div>' +
 '<div class="pk-mid"><div class="pk-pot"></div><div class="pk-shared">' + new Array(6).join('<span class="pk-card"></span>') + "</div></div></div>" +
 '<div class="pk-bar"><div class="pk-say" aria-live="polite"></div><div class="pk-acts"></div></div></div>' +
 '<div class="pk-why" id="pk-why" hidden></div><div class="pk-over" hidden></div>';

function q(s) { return body.querySelector(s); }
var tableEl = q(".pk-table"), sayEl = q(".pk-say"), actsEl = q(".pk-acts"), overEl = q(".pk-over"), potEl = q(".pk-pot");
var sharedEls = body.querySelectorAll(".pk-shared .pk-card");
var seats = [];

/* oyuncular masanın çevresine eşit aralıkla oturur: sen altta, sıra saat yönünde (soldan) ilerler */
function make_seats(count) {
 seats.forEach(function(s) { s.el.remove(); });
 seats = [];
 for (var k = 0; k < count; k++) {
  var el = document.createElement("div");
  el.className = "pk-seat" + (k ? "" : " is-me");
  el.innerHTML = CARD2 + '<span class="pk-plate"><b class="pk-name"></b><span class="pk-cash"></span><i class="pk-dealer" title="' + t("Krupiye düğmesi", "Dealer button") + '">D</i></span><span class="pk-tag"></span><span class="pk-bet"></span>';
  var a = 2 * Math.PI * k / count, x = -316 * Math.sin(a), y = k ? 148 * Math.cos(a) : 139;
  var len = Math.sqrt(x * x + y * y), dx = -x / len, dy = -y / len;
  var hw = k ? 90 : 90, hh = k ? 60 : 72;
  var go = Math.min(Math.abs(dx) > .01 ? hw / Math.abs(dx) : 1e9, Math.abs(dy) > .01 ? hh / Math.abs(dy) : 1e9);
  el.style.setProperty("--x", x.toFixed(1) + "px");
  el.style.setProperty("--y", y.toFixed(1) + "px");
  el.style.setProperty("--bx", (dx * go).toFixed(1) + "px");
  el.style.setProperty("--by", (dy * go).toFixed(1) + "px");
  tableEl.appendChild(el);
  var f = function(c) { return el.querySelector(c); };
  seats.push({ el: el, cards: el.querySelectorAll(".pk-card"), name: f(".pk-name"), cash: f(".pk-cash"), tag: f(".pk-tag"), bet: f(".pk-bet") });
 }
}

function set_card(el, card) {
 if (!card) {
  el.removeAttribute("data-face");
  el.removeAttribute("data-red");
  el.removeAttribute("role");
  el.removeAttribute("aria-label");
  el.innerHTML = "";
  return;
 }
 el.setAttribute("role", "img");
 if (card === "blinded") {
  el.setAttribute("data-face", "back");
  el.removeAttribute("data-red");
  el.setAttribute("aria-label", t("kapalı kart", "face-down card"));
  el.innerHTML = "";
  return;
 }
 var suit = card.charAt(0), rank = Number(card.slice(1)), r = GUI_RANKS[rank] || String(rank), s = GUI_SUITS[suit];
 el.setAttribute("data-face", "up");
 el.toggleAttribute("data-red", suit === "h" || suit === "d");
 el.setAttribute("aria-label", { c: t("sinek", "clubs"), d: t("karo", "diamonds"), h: t("kupa", "hearts"), s: t("maça", "spades") }[suit] + " " + r);
 el.innerHTML = "<b>" + r + "</b><i>" + s + "</i>";
}

function gui_lay_board_card(n, card) { set_card(sharedEls[n], card); }

function show_pot() { potEl.innerHTML = "<small>" + t("Pot", "Pot") + "</small> " + tl(get_pot_size() + global_pot_remainder); }

/* hilite: 0 yok, 1 sıradaki oyuncu, 2 kazanan */
function write_player(n, hilite, show_cards) {
 var p = players[n], s = seats[n], folded = p.status == "FOLD", bust = p.status == "BUST";
 if (players[0].status == "BUST" || players[0].status == "FOLD") show_cards = 1;
 if (n == 0) HUMAN_GOES_ALL_IN = folded || bust ? 0 : has_money(0) ? HUMAN_GOES_ALL_IN : 1;
 var up = n == 0 || show_cards;
 set_card(s.cards[0], folded && n ? "" : p.carda && (up ? p.carda : "blinded"));
 set_card(s.cards[1], folded && n ? "" : p.cardb && (up ? p.cardb : "blinded"));
 s.el.classList.toggle("is-turn", hilite == 1);
 s.el.classList.toggle("is-win", hilite == 2);
 s.el.classList.toggle("is-fold", folded);
 s.el.classList.toggle("is-bust", bust);
 s.el.classList.toggle("is-dealer", n == button_index);
 s.name.textContent = p.name;
 s.name.title = p.name;
 s.cash.textContent = tl(p.bankroll);
 s.tag.textContent = p.note || (folded ? t("Çekildi", "Folded") : bust ? t("Battı", "Bust") : p.carda && !has_money(n) ? t("Hepsi", "All in") : p.act || "");
 s.bet.textContent = p.subtotal_bet ? tl(p.subtotal_bet) : "";
}

function say(title, text) { sayEl.innerHTML = "<strong>" + pk_esc(title) + "</strong>" + (text ? "<span>" + text + "</span>" : ""); }

/* düğmeler: {label, key, main, run} ya da {group: etiket, items: [...]} */
function set_actions(list) {
 var had = actsEl.contains(document.activeElement) || document.activeElement === document.body;
 actsEl.innerHTML = "";
 (list || []).forEach(function(d) {
  if (d.group) {
   var g = document.createElement("div");
   g.className = "pk-raise";
   g.setAttribute("role", "group");
   g.setAttribute("aria-label", d.group);
   g.innerHTML = "<span>" + d.group + "</span>";
   var row = document.createElement("div");
   d.items.forEach(function(x) { row.appendChild(make_button(x)); });
   g.appendChild(row);
   actsEl.appendChild(g);
  } else actsEl.appendChild(make_button(d));
 });
 var first = actsEl.querySelector(".is-primary");
 if (first && had && overEl.hidden && !document.querySelector("dialog[open]")) first.focus({ preventScroll: true });
}

function make_button(d) {
 var b = document.createElement("button");
 b.type = "button";
 b.className = d.main ? "is-primary" : "";
 if (d.key) { b.dataset.key = d.key; b.setAttribute("aria-keyshortcuts", d.key); }
 if (d.title) b.title = d.title;
 b.innerHTML = d.label + (d.key ? " <kbd>" + d.key + "</kbd>" : "");
 b.addEventListener("click", d.run);
 return b;
}

document.addEventListener("keydown", function(e) {
 if (e.ctrlKey || e.metaKey || e.altKey || e.repeat || !overEl.hidden || document.querySelector("dialog[open]") || /^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName)) return;
 var b = actsEl.querySelector('[data-key="' + (e.key || "").toUpperCase().replace(/[^A-Z]/g, "") + '"]');
 if (b) { e.preventDefault(); b.click(); }
});

/* ---------- pencereler ---------- */
function close_window() {
 overEl.hidden = true;
 overEl.innerHTML = "";
 q(".pk-room").inert = false;
}

function open_window(html, buttons, label) {
 overEl.innerHTML = '<div class="pk-sheet" role="dialog" aria-modal="true" aria-label="' + label + '">' + html + '<div class="pk-sbtns"></div></div>';
 buttons.forEach(function(d) { overEl.querySelector(".pk-sbtns").appendChild(make_button(d)); });
 overEl.hidden = false;
 q(".pk-room").inert = true;
 var first = overEl.querySelector("input, .is-primary");
 first.focus({ preventScroll: true });
 if (first.select) first.select();
}

overEl.addEventListener("keydown", function(e) {
 if (e.key === "Escape" && !document.fullscreenElement) { var b = overEl.querySelectorAll(".pk-sbtns button"); b[b.length - 1].click(); }
});

function change_name() {
 open_window("<h3>" + t("Adın", "Your name") + '</h3><input type="text" maxlength="14" aria-label="' + t("Adın", "Your name") + '" value="' + pk_esc(players[0].name).replace(/"/g, "&quot;") + '">', [
  { label: t("Kaydet", "Save"), main: true, run: function() {
   var name = overEl.querySelector("input").value.trim();
   if (name) {
    players[0].name = name;
    seats[0].name.textContent = name;
    setLocalStorage("playername", name);
   }
   close_window();
  } },
  { label: t("Vazgeç", "Cancel"), run: close_window }
 ], t("Adın", "Your name"));
 overEl.querySelector("input").addEventListener("keydown", function(e) { if (e.key === "Enter") overEl.querySelector(".is-primary").click(); });
}

function show_details(rows) {
 open_window("<h3>" + t("El ayrıntıları", "Hand details") + "</h3><table><thead><tr><th>" + t("Oyuncu", "Player") + "</th><th>" + t("Yatırdı", "Put in") + "</th><th>" + t("Aldı", "Won") + "</th><th>" + t("Fark", "Net") + "</th></tr></thead><tbody>" + rows.map(function(r) {
  var d = r.won - r.put;
  return "<tr><td>" + pk_esc(r.name) + "</td><td>" + r.put + "</td><td>" + r.won + "</td><td>" + (d > 0 ? "+" : d < 0 ? "−" : "") + Math.abs(d) + "</td></tr>";
 }).join("") + "</tbody></table>", [{ label: t("Kapat", "Close"), main: true, run: close_window }], t("El ayrıntıları", "Hand details"));
}

function show_end(title) {
 var sec = Math.round((new Date - START_DATE) / 1000), min = Math.floor(sec / 60);
 var time = (min ? min + t(" dakika ", " min ") : "") + sec % 60 + t(" saniye", " s");
 var watch = !has_money(0) && number_of_active_players() > 1;
 open_window("<h3>" + title + "</h3><p>" + t(NUM_ROUNDS + " el oynadın, " + time + " sürdü.", "You played " + NUM_ROUNDS + (NUM_ROUNDS == 1 ? " hand" : " hands") + " in " + time + ".") + "</p>", [
  { label: t("Yeniden oyna", "Play again"), main: true, run: new_game },
  { label: watch ? t("Rakipleri izle", "Watch the others") : t("Masaya bak", "View the table"), run: function() { close_window(); if (watch) new_round(); } }
 ], title);
}

/* ---------- senin sıran ---------- */
function my_hand_name() {
 if (!board[0]) return "";
 var w = get_winners([ players[0] ]);
 return w ? hand_bi(w[0].hand_name) : "";
}

function ask_human() {
 var me = players[0], to_call = Math.min(current_bet_amount - me.subtotal_bet, me.bankroll), hand = my_hand_name();
 write_player(0, 1, 0);
 say(t("Sıra sende", "Your turn"), (to_call ? t("Görmek için " + to_call + " TL gerekiyor.", "It costs " + to_call + " TL to call.") : t("Ödenecek bahis yok; pas geçebilirsin.", "There is no bet to match; you can check.")) + (hand ? " " + t("Elin: ", "Your hand: ") + "<b>" + hand + "</b>." : ""));
 var list = [];
 if (to_call) list.push({ label: t("Çekil", "Fold"), key: "F", run: human_fold });
 list.push({ label: to_call ? t("Gör · ", "Call · ") + tl(to_call) : t("Pas", "Check"), key: "C", main: true, run: human_call });
 if (to_call < me.bankroll) {
  var first = current_min_raise, start = first < 20 ? 20 : first + 20, sums = [ first ];
  for (var i = 0; i < 5; i++) sums.push(start + 20 * i);
  var items = sums.filter(function(v) { return v > 0 && v + to_call < me.bankroll; }).map(function(v) {
   return { label: String(v), title: t("Toplam ", "Pay ") + tl(v + to_call) + t(" öde", " in total"), run: function() { handle_human_bet(v); } };
  });
  items.push({ label: t("Hepsi", "All in"), title: tl(me.bankroll), run: function() { handle_human_bet(me.bankroll); } });
  list.push({ group: current_bet_amount ? t("Artır", "Raise by") : t("Bahis", "Bet"), items: items });
 }
 set_actions(list);
}

/* sıra başkasındayken: elenmiş oyuncu istediği an yeni oyuna geçebilir */
function idle_actions() {
 set_actions(players[0].status == "BUST" ? [ { label: t("Yeniden oyna", "Play again"), run: new_game } ] : []);
}

var toggle = document.getElementById("pk-why-toggle");
toggle.addEventListener("change", function() {
 root.classList.toggle("pk-why-on", toggle.checked);
 document.getElementById("pk-why").hidden = !toggle.checked;
 pk_render();
});
init();
})();
