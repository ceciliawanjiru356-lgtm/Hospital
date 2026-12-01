const numbers = [1,2,3,4,5,6]

const results = numbers.map((number)=>{
    return number
})

console.log(results)

const patients = [
    {id: 1,name: 'Cecilia Kinyua'},
    {id: 2,name: 'Joy Mumbe'},
    {id: 3,name: 'Liz Nyaguthii'}
]

const mary = patients.filter((patient)=>{
    return patient.name === 'Mary Awino'
})

const namePatients = patients.map((patient)=>(
    <p key={patient.id}>{patient.name}</p>
))

const paientNames = patients.map((patient)=>{
    return patient.name
})
console.log(patientNames)

// **********
const nambas = [12,23,54,65,23]
const namba = nambas.filter((number)=>{
    return number > 25;
})
[54,65]