package com.example.etanolougasolina;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.CheckBox;
import android.widget.EditText;
import android.widget.ListView;
import android.widget.RadioButton;
import android.widget.Spinner;
import android.widget.TextView;
import android.widget.Toast;
import java.util.ArrayList;
import java.util.Locale;

public class MainActivity extends Activity {

    // Litros de cada opção do Spinner, na mesma ordem do strings.xml
    private static final int[] TANQUES = {47, 55, 60, 14};
    private static final Locale BR = new Locale("pt", "BR");

    private Spinner spinnerVeiculo;
    private EditText editEtanol;
    private EditText editGasolina;
    private RadioButton radio70;
    private CheckBox checkTanque;
    private TextView textResultado;
    private final ArrayList<String> historico = new ArrayList<String>();
    private ArrayAdapter<String> adapter;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        spinnerVeiculo = (Spinner) findViewById(R.id.spinnerVeiculo);
        editEtanol = (EditText) findViewById(R.id.editEtanol);
        editGasolina = (EditText) findViewById(R.id.editGasolina);
        radio70 = (RadioButton) findViewById(R.id.radio70);
        checkTanque = (CheckBox) findViewById(R.id.checkTanque);
        textResultado = (TextView) findViewById(R.id.textResultado);
        ListView lista = (ListView) findViewById(R.id.listaHistorico);
        Button botao = (Button) findViewById(R.id.botaoCalcular);

        adapter = new ArrayAdapter<String>(this, android.R.layout.simple_list_item_1, historico);
        lista.setAdapter(adapter);

        botao.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                calcular();
            }
        });
    }

    private void calcular() {
        double etanol = lerPreco(editEtanol);
        double gasolina = lerPreco(editGasolina);

        if (etanol <= 0 || gasolina <= 0) {
            Toast.makeText(this, "Digite os dois preços", Toast.LENGTH_SHORT).show();
            return;
        }

        double limite = radio70.isChecked() ? 0.70 : 0.75;
        double relacao = etanol / gasolina;
        String melhor = relacao <= limite ? "Etanol" : "Gasolina";

        String resultado = String.format(BR, "Abasteça com %s\nO etanol está a %.1f%% da gasolina",
                melhor, relacao * 100);

        if (checkTanque.isChecked()) {
            int litros = TANQUES[spinnerVeiculo.getSelectedItemPosition()];
            // Custo para rodar a mesma distância de um tanque de gasolina
            double custoGasolina = litros * gasolina;
            double custoEtanol = (litros / limite) * etanol;
            double economia = Math.abs(custoGasolina - custoEtanol);
            resultado += String.format(BR,
                    "\nTanque cheio de %s: R$ %.2f\nEconomia na mesma distância: R$ %.2f",
                    melhor.toLowerCase(BR),
                    litros * (melhor.equals("Etanol") ? etanol : gasolina),
                    economia);
        }

        textResultado.setText(resultado);
        historico.add(0, String.format(BR, "%s | E R$ %.2f | G R$ %.2f", melhor, etanol, gasolina));
        adapter.notifyDataSetChanged();
        Toast.makeText(this, "Cálculo salvo no histórico", Toast.LENGTH_SHORT).show();
    }

    // Aceita vírgula ou ponto; devolve -1 se o campo estiver inválido
    private double lerPreco(EditText campo) {
        try {
            return Double.parseDouble(campo.getText().toString().replace(',', '.'));
        } catch (NumberFormatException e) {
            return -1;
        }
    }
}
