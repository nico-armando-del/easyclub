/*
  LES FAITS COMMUNS DU SITE, ÉCRITS UNE SEULE FOIS.

  Une adresse, un numéro : s'il apparaît sur plusieurs pages, il vient d'ici.
  Les prix ne sont plus affichés (décision de Nico, 4 novembre 2026) : « il faut
  nous consulter ». Le contrôle (scripts/controle_seo.py) refuse tout taux publié.
  Source des droits par offre : /Users/bertone/Dev/onclub/
  lib/entitlements/index.ts (FORMULE_MINIMALE), relue le 30 novembre 2026 : la saison
  suivante passe dans Mini, Cluby seulement dans Pro Max IA.
*/

import { TACHES } from './temps'

export const SITE = 'https://oncluby.com'
export const NOM = 'OnCluby'
export const EMAIL = 'onclub.contact@gmail.com'
export const INSTAGRAM = 'https://www.instagram.com/onclub.app/'
export const WHATSAPP = '33645049227'
export const WHATSAPP_AFFICHE = '+33 6 45 04 92 27'
/** L'agenda des démos : trente minutes en visio. */
export const CALENDLY = 'https://calendly.com/oncluby/30min'
export const ACCROCHE = 'Votre club, tout en un.'

/**
  « Il est 23 h 04. » (récit §9.2, maquettes §H.9) : l'heure de l'appareil, le soir
  seulement (20 h à 2 h), au-dessus de la notification de la case vide. Rien ne part
  nulle part. ÉTEINT tant que Nico ne l'a pas validé.
*/
export const HEURE_DU_SOIR = false
export const PHRASE_BUT = 'Le but d’un club, c’est de créer des moments. Pas de subir l’administratif.'

/** Message par défaut d'une demande de démo. */
export const MESSAGE_DEMO = 'Bonjour, je voudrais une démo d’OnCluby pour notre association.'

export const lienWhatsApp = (texte: string = MESSAGE_DEMO) =>
  `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(texte)}`

export const lienEmail = (sujet: string, corps: string) =>
  `mailto:${EMAIL}?subject=${encodeURIComponent(sujet)}&body=${encodeURIComponent(corps)}`

/** Mise en route, telle que vendue par la présentation. */
export const MISE_EN_ROUTE = 'En ligne en quinze jours, avec une pré-livraison au dixième jour pour tout valider ensemble.'

/** À la place des prix : l'association nous demande son tarif. */
export const TARIF = 'Sur devis'
export const TARIF_PHRASE = 'Le tarif dépend de votre club. Pour le connaître, il faut nous consulter.'

export type CleOffre = 'mini' | 'pro' | 'max'

/*
  LES HEURES D'UNE OFFRE SE CALCULENT, ELLES NE SE TAPENT PAS : la somme des
  minutes rendues (TACHES, src/data/temps.ts) des tâches que l'offre couvre,
  la sienne et celles des offres d'en dessous, arrondie à l'heure. Déplacer une
  tâche d'offre (la rentrée suivante passée dans Mini le 30 novembre) change
  donc les heures sans autre retouche.
*/
const RANG_OFFRE: Record<CleOffre, number> = { mini: 0, pro: 1, max: 2 }
const heuresDe = (cle: CleOffre) =>
  Math.round(Object.values(TACHES).filter((t) => RANG_OFFRE[t.offre] <= RANG_OFFRE[cle]).reduce((s, t) => s + t.gainMin, 0) / 60)

export type Offre = {
  cle: CleOffre
  nom: string
  heures: number
  ouvre: string[]
  phare?: boolean
}

/*
  CE QUE CHAQUE OFFRE OUVRE. Une ligne = un droit de FORMULE_MINIMALE, dit en
  mots de bureau. Rien qui ne soit servi aujourd'hui : la billetterie est
  « à venir » dans le produit (A_VENIR), elle n'apparaît donc pas ici.
*/
export const OFFRES: Offre[] = [
  {
    cle: 'mini',
    nom: 'OnCluby Mini',
    heures: heuresDe('mini'),
    ouvre: [
      'Inscriptions en ligne et séances d’essai',
      'Formulaire d’inscription sur mesure',
      'Paiement par carte, ou échéancier encaissé par le club',
      'Relance d’un bouton et suivi des paiements',
      'Pièces justificatives, vérifiées par le bureau',
      'Messages aux familles, par e-mail et WhatsApp',
      'Cours et horaires, licences et exports',
      'Saison suivante et réinscriptions',
    ],
  },
  {
    cle: 'pro',
    nom: 'OnCluby Pro',
    heures: heuresDe('pro'),
    phare: true,
    ouvre: [
      'Tout Mini',
      'Planning des coachs, salles et terrains',
      'Espace coach, convocations et compo du match',
      'Effectifs',
      'Événements et stages',
      'Liste d’attente',
      'Le site du club, à vos couleurs',
    ],
  },
  {
    cle: 'max',
    nom: 'OnCluby Pro Max IA',
    heures: heuresDe('max'),
    ouvre: [
      'Tout Pro',
      'Cluby, l’assistant, sans limite de questions',
      'Le site modifiable, avec Cluby',
      'Pièces justificatives lues par l’IA',
      'Bon ou mauvais payeur, d’un coup d’œil',
      'La boutique, en ligne et au comptoir',
    ],
  },
]

export const NOM_OFFRE: Record<CleOffre, string> = { mini: 'Mini', pro: 'Pro', max: 'Pro Max IA' }

/** Frais de carte Stripe, à la charge de l'association. Source consultée le 9 octobre 2026. */
export const FRAIS_CARTE = {
  texte: '1,5 % + 0,25 € par paiement',
  pourcentage: 0.015,
  fixeCents: 25,
  source: 'https://stripe.com/fr/pricing',
  consulte: '9 octobre 2026',
}

export const INJEP = {
  chiffre: '39 %',
  texte: 'des bénévoles des associations sportives citent les tâches administratives parmi ce qu’ils font : c’est leur activité la plus citée.',
  source: 'https://injep.fr/publication/les-benevoles-des-associations-sportives-plus-souvent-des-hommes-jeunes-et-des-parents/',
  titreSource: 'INJEP, Analyses & synthèses n° 71, octobre 2023',
}

/** Les six familles de fonctionnalités, dans l'ordre du menu. */
export const FAMILLES = [
  { cle: 'Inscrire', ancre: 'inscrire', phrase: 'La famille s’inscrit seule, le bureau ne ressaisit rien.' },
  { cle: 'Encaisser', ancre: 'encaisser', phrase: 'L’argent rentre dès l’inscription, chaque euro dû reste visible.' },
  { cle: 'Organiser', ancre: 'organiser', phrase: 'La saison, les groupes et les équipes, sans tout refaire.' },
  { cle: 'Communiquer', ancre: 'communiquer', phrase: 'Les bonnes familles reçoivent le bon message.' },
  { cle: 'Vendre', ancre: 'vendre', phrase: 'Les maillots et les stages, vendus sans cagnotte à part.' },
  { cle: 'Piloter', ancre: 'piloter', phrase: 'Les chiffres, les exports et les licences, prêts quand il faut.' },
] as const

export type Famille = (typeof FAMILLES)[number]['cle']
export const CLES_FAMILLES = FAMILLES.map((f) => f.cle) as [Famille, ...Famille[]]

/** Les types d'association proposés dans le parcours de démo. */
export const TYPES_ASSOCIATION = [
  { cle: 'sport', nom: 'Club de sport' },
  { cle: 'musique', nom: 'École de musique' },
  { cle: 'danse', nom: 'École de danse' },
  { cle: 'theatre', nom: 'Théâtre' },
  { cle: 'langues', nom: 'Langues' },
  { cle: 'autre', nom: 'Autre association' },
] as const

/** Ce qui pèse le plus, étape 3 du parcours de démo. */
export const CE_QUI_PESE = [
  { cle: 'inscriptions', nom: 'Les inscriptions' },
  { cle: 'paiements', nom: 'Les paiements' },
  { cle: 'relances', nom: 'Les relances' },
  { cle: 'pieces', nom: 'Les pièces justificatives' },
  { cle: 'equipes', nom: 'Les équipes et les convocations' },
  { cle: 'boutique', nom: 'La boutique' },
  { cle: 'site', nom: 'Le site' },
] as const
