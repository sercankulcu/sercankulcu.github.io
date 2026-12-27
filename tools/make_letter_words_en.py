# -*- coding: utf-8 -*-
"""English word lists of Five Letters and Six Letters (the English pages only).

    python tools/make_letter_words_en.py <folder of an unpacked SCOWL release>

Writes game/assets/words/words-five-letters-en.json and words-six-letters-en.json, built like the
Turkish files: wordsFiveLetters (answers) and allwordsFiveLetters (accepted guesses), in capitals.
Source, licence and the crude word filter are those of tools/make_english_words.py.

Guesses: SCOWL up to level 80, without crude words.
Answers: SCOWL up to level 35, less the plurals, -S / -ED / -ING forms, comparatives and the words
in SKIP (read one by one: rare, crude, insulting or gloomy words, names, spellings that differ
between American and British English), plus the words in ADD.
The daily answer follows the file order (dailyIndex in the game), so the answers are shuffled with a
fixed seed. Changing SKIP, ADD or the seed changes every coming daily word: a player who has a round
under way that day gets another word. Do it only when needed.
"""
import io, json, os, random, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_english_words import clean, levels

SEED = 20261227

SKIP = {}
ADD = {}
SKIP[5] = '''
abate abbot abhor abode abort abuse acrid affix afoot alibi allay allot aloft amble amiss angst annul antic appal aptly arbor ardor armor arson ashen
atone aural avert axiom balmy bandy baste baulk bawdy bayou befit belch belie beset bible bigot biped bleat blimp blitz blurt booty booze borne bosom
botch bowel brash brawn briny broil brunt brute budge buggy bully burly burnt burro butte buxom cacti cagey calve canny caper carat caulk chafe chaff
chasm cheep chide chili china choke cigar cinch circa clack clank cleat cleft clime cluck clung cocky colic color corps covet crass crept crony crook
croon crude curio cynic dally datum daunt death decoy decry deify deign demon devil dimer dirge ditto ditty doily dopey douse dowdy downy dowry drawl
drily droll dross drunk dryly dully dummy dumpy dunce dunno dwarf dwelt edger eerie elegy elude enact endow enema enrol ensue erect ethos evict exalt
expel extol exude exult fagot farce fatal fatty favor feces feign feint felon fetid fetus fiber fibre fiche fiend fiery filch filet filly filmy finch
fiver flail flout flung flunk focal fogey foist folly foray forgo forte fount foyer franc fraud freak friar frill frock frond fungi furor gable gaily
gamut gaudy gavel gawky genie genii ghoul gimme girth glean glint gloom gnarl gnash goner gonna goody gooey gouge grave grief gripe groin grope gross
gruel gruff guile guise gulch gully guppy gusty halon harem harry havoc heady heath heave hippy homey honor horde hotly hovel huffy humor idiot impel
inane incur inert infix inlay inter irate jetty junta karat kinda kinky knoll labor laden lager leapt leery lemme leper letup levee libel liken liter
lithe litre liven livid loath loony louse lousy lowly lupin lurid lusty lymph lynch madam madly mamma mange mangy manic manly maria matte maxim mealy
meter metre miaow mince modal molar moldy moron mould moult mourn mousy mover mucus musty naked nappy nasty natty newsy ninny nippy nobly noose nymph
oases obese octal oddly odour olden opium outdo ovary overt paddy pagan pansy papal parka patty peeve penal pence pends peony peter phony pious pithy
pokey polyp preen primp prise privy proxy prude psych pudgy purge qualm rabbi rabid ratty ravel recur redid remit repel resin retch revel revue rifle
rigor riser roach roman rotor rouge ruddy rummy rumor saber sabre sally salve sassy saucy savor scald scaly scram seedy sever shack shame sheaf shear
shire shirk shoal shuck sidle sigma sinew singe sissy sizer skein skulk slain slake slash slave sleet slime slung slunk slyly smear smelt smite smock
smote snare snipe snuff sooty sorta spank spasm spate spelt spilt splat spook spore spunk spurn staid stank stave stink stint strew stung stunk suave
sunup surly swill swine sworn swung tacit taint taper tarry tatty tawny tenet tepee theta thief thong throb tilde tinge tinny tipsy tonal tonne torso
toxic toxin tripe trite troll tumor udder ulcer uncut undid undue unfit unman unsay unset urine usurp uteri valor vapor venom vigor viper viral virus
vodka vogue vomit vouch vying waive waken wanna whack whirr whizz whoop winch wispy woody wordy wound wrath wreak wrest wrung yokel
'''.split()
# Left out by the rules, or a little rarer, but good answers.
ADD[5] = '''
being biker bleed bongo breed chaos chump creed decaf decor derby detox dicey diver elder elves fjord frizz funky gizmo glitz greed gumbo gusto gutsy
hippo howdy hyper icing jazzy jeans karma lasso later liver loner lower lying macro meaty minty modem nerdy older pixel promo raspy rerun salsa setup
silky skier sling softy stash stoic tangy tarot trike tweed unzip vegan wacky wider yucky yummy
'''.split()
SKIP[6] = '''
abduct abject abound abrupt absurd abuser accede accost accrue acumen adjoin adrift adroit aerial affirm aflame aghast albeit albino alcove alight
alkali allege allude amidst amoeba amoral ampere amulet analog anemia anemic anoint anorak anyhow apiece aplomb appall append arable arbour arcane
ardour arisen armory armour artery ashcan assail assent asthma astray asylum attest auburn august averse avowal awoken azalea backer bandit banish
barren barter bearer bedbug bedder bedlam beeper beeves befall befell beggar behead beheld belfry bemoan bemuse benign bereft bestow betcha betray
bettor bicker bidden bigamy billow bitmap blamer bleary blight blithe bloody blotch bobcat bodice boggle bomber bootee bovine boxcar braise brassy
brawny breast bridal broach brutal bugler bullet bungle bunion burble burgle burial burlap bursar caddie cajole calico caller callow callus cancer
candor canine canker caress carnal cartel casket caster catnap caucus causal caveat cavort censor center centre chaste chatty cheque chilli chintz
chubby chummy cipher citric clamor claret cleave clench clergy cleric cloven coerce coffin cogent cognac coldly colour comely concur condom condor
consul convex coolly cooper copier cordon cornea corpse corpus corset cortex cosily covert coward cozily crabby craggy cretin crotch crummy cupful
curdle cyclic daemon damsel darkly deacon deaden deadly dearly dearth debase debris debtor debunk deceit deduct deface defame defile deform deftly
deject delude demean demise demote demure deport depose deride desist despot detain devoid devout dialog diaper dilate discus dismal disown distil
disuse dither docile dorsal drafty dreamt dreary dredge drivel drowse drudge duress eczema effigy egoism embalm embark embody emboss embryo encase
encode endear endive engulf enmity enrage enroll ensign entail entity entrap enzyme equine equity errant ethnic eulogy excise exempt exhort exhume
expend expiry extant extort facial facile faeces famine favour feeler feline felony female fervor fester fetish fetter feudal fezzes fiasco fibber
fickle fiddly filthy fiscal fisher fitful flabby flatly flavor fleecy fleshy flinch florid flunky fodder foible folksy foment fondle forego forger
forgot fracas french frieze frilly frisky frizzy fulfil furore gaiety galley gambit gander garble garish garnet garret garter gasket gender genera
gentry ghetto gibber girder girdle glassy glibly glower goalie goatee goggle gopher gospel gotten grader grater graven grease grille grimly grisly
grouse grovel grower groyne guffaw guinea gullet gunman gunmen gunner gusher gyrate hacker haggle hanker harass harbor harlot harrow hatred hearse
hearty heifer herald hereby herein heresy hernia heroin herpes heyday hiatus hijack hither hobbit hobnob holdup homely honour hooter horrid horror
hotbed hubbub hugely humbly humbug humour hurrah hurtle hymnal hyphen idiocy impale impart impede impend impish impure inborn inbred incite indeed
indict induct infamy infant infect infirm infuse ingest injure inlaid insane instep instil insult intern invert italic jabber jailer jalopy jaunty
jersey jester jiggle jostle jovial joyous junket junkie justly keenly kidnap killer kipper knotty kowtow labour lambda lament lander larvae larynx
lastly lather laxity layman laymen leaden learnt ledger leeway legion legume lesion lessen lethal levity liable lichen limber linear linker liquor
litany loader loafer loathe locale locust lodger logger loiter loonie lunacy lupine luster lustre madame madcap madden madman madmen maggot magnum
malady malice malign mangle maniac mapper marrow marshy martin martyr matron maxima mayhem meager meagre measly meekly menace menial mettle midget
milker minion minnow minuet misery misfit mislay misled misuse mohair morass morbid morgue morose mortal motley mouldy mucous mugger murder mutant
mutate mutely mutiny myopic myriad napalm naught nausea negate nether nettle neural neuron neuter newton nicety nimbly nipple nitwit nougat nought
nuclei nudity oblige oblong obsess obtuse ocular oddity odious offend omelet onrush oodles optima orator ordain ordeal orphan ouster outdid outran
outwit overdo pacify pallid pallor paltry pamper pander pantie papacy papyri parlor parole parsec parser parson passer pastor pathos patter paunch
pauper pedant pedlar pelvic pelvis pended perish peruse pester petrol pewter phlegm phobia phoney photon physic pickax pickup piddle pigpen pilfer
pimple pimply pinion piracy pistol placid plague plaice planar pliant plight plough poison porous portly possum powwow prefab prepay primer primly
prison proton pseudo psyche pueblo puffer pumice pummel pundit punish punter purify pusher putrid putter quarry quaver queasy quorum rabble racial
racism racist racket radial radium rafter raider ramrod rancid rancor rankle ransom rashly raster ratify ravage ravish realty reaper rebate rebind
reborn rebuff rebuke recant recede recoil recoup rectal rector redden redone redraw refute regale regent rehash rejoin relaid relent remade remiss
renege repaid repeal repose repute reread resale retina retype revamp revere revert revile revoke ridden rigour rioter robber rooter rosary rotary
rotund rubric rueful rumour rumple sadden sadism sadist sallow sanity savage savior savory savour scalar scanty scorer scotch screwy scribe scruff
seaman seamen secede sedate seduce seethe senile sentry sequin serene sermon server setter sewage sexism sexist shanty shaven sheath sheave sheikh
sherry shrank shrunk sicken sickle sickly sierra signer sinewy sinful sinner siphon sitter sleazy sliver sluice smoker sniper snitch snooty sodden
sodium sodomy solace solder somber sombre sordid sorely spigot spinal spleen splint spoilt sprang sprung squall squire stanch stanza starve stater
stench stifle stigma stodgy stolid storey strata strewn strife strode strove strung stubby stupid stupor stylus subdue sublet subset succor sucker
suckle suffer suitor sulfur sultry sundry sunlit supple swathe tallow tamely tamper tanker tartan tartar tassel tattle taught tawdry tedium teeter
teethe tenure termly terror tester testis tether theist thence thieve thinly thrash thresh thrice thwart tidbit tirade titbit titter toddle tomboy
tonsil torque torrid totter toupee tousle trance trashy trauma treble tripos troupe truant truism tryout tumour tumult tundra tureen turgid turner
tussle twinge typhus typify tyrant unborn undone unduly unison unpick unread unsaid unseat unsung unwary unwell upheld upshot uptown upturn urbane
uterus vagary valise valour vandal vapour velour veneer vermin victim victor vigour vilify virgin virile voodoo vortex vulgar waddle waiver walker
wallop wallow wanton warble waylay weapon wedder weirdo welder welter whaler whence whilst whinny whisky whiten wicket wigwam wilful woolen woolly
wretch wright writhe yonder zombie
'''.split()
# Left out by the rules, or a little rarer, but good answers.
ADD[6] = '''
acidic acting alpine always arctic attune backup baking bangle bigwig bluish blurry bookie boring bouncy boxing brewer buffer buyout casing closer
cooler curler damper daring dating deafen deploy during eatery eating eerily eldest ending faster flying fridge gazebo gratis herbal higher honest
hubcap jagged knives laptop larger latest lazily lender lineup lining living loving mantra markup midair mister modest moving nearer number oldest
opener oriole outage outbid outing payday piglet pigsty pompom prewar pricey priest racing ragged rating reggae retake rowing rugged satiny saying
sewing sitcom skiing slalom snazzy sooner sorbet sporty surfer swatch taller taster timing tiring toasty tropic unease unplug unroll utopia veggie
wicked wiring wolves
'''.split()


def derived(w, known):
    """A plural, an -S / -ED / -ING form or a comparative of another word."""
    if w.endswith('s') and not w.endswith('ss') and (
            w[:-1] in known or (w.endswith('es') and w[:-2] in known) or (w.endswith('ies') and w[:-3] + 'y' in known)):
        return True
    for end in ('ed', 'ing'):
        b = w[:-len(end)]
        if w.endswith(end) and (b in known or b + 'e' in known or (len(b) > 2 and b[-1] == b[-2] and b[:-1] in known)
                                or (b.endswith('i') and b[:-1] + 'y' in known)):
            return True
    return (w.endswith('er') and w[:-2] + 'est' in known) or (w.endswith('est') and w[:-3] + 'er' in known)


def main(src):
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game', 'assets', 'words')
    level = levels(src)
    for size, name in ((5, 'five'), (6, 'six')):
        guesses = {w for w in level if len(w) == size and clean(w)}
        skip = set(SKIP[size])
        answers = {w for w in guesses if level[w] <= 35 and not derived(w, level) and w not in skip} | set(ADD[size])
        if not answers <= guesses:
            sys.exit('Not in the guess list: ' + ' '.join(sorted(answers - guesses)))
        answers = sorted(answers)
        random.Random(SEED + size).shuffle(answers)
        key = name.capitalize() + 'Letters'
        data = {'words' + key: [w.upper() for w in answers], 'allwords' + key: [w.upper() for w in sorted(guesses)]}
        path = os.path.join(out, 'words-%s-letters-en.json' % name)
        io.open(path, 'w', encoding='utf-8', newline='\n').write(json.dumps(data, separators=(',', ':')) + '\n')
        print('%s: %d answers, %d guesses' % (os.path.basename(path), len(answers), len(guesses)))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
